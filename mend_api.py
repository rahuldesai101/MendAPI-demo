import glob
import os
import re
import subprocess
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

breaking_change = os.environ.get(
    "BREAKING_CHANGE",
    "Stripe deprecated stripe.Charge.create(). Migrate all calls to stripe.PaymentIntent.create(amount=..., currency=..., confirm=True, payment_method=...)."
)

candidate_files = [
    p for p in sorted(glob.glob("**/*.py", recursive=True))
    if not p.startswith("test_") and p not in ("mend_api.py", "watch_releases.py")
]

matched_files = [
    p for p in candidate_files
    if "Charge.create" in open(p, "r", encoding="utf-8").read()
] or candidate_files

def patch_file(path, feedback=""):
    with open(path, "r", encoding="utf-8") as f:
        code = f.read()

    extra = f"\nPrevious test failure to fix:\n{feedback}\n" if feedback else ""
    prompt = f"""You are MendAPI, an automated API migration agent.
Breaking change: {breaking_change}
{extra}
Return ONLY valid Python code with no markdown fences or explanations.

File: {path}
{code}
"""
    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    raw = resp.choices[0].message.content.strip()
    fixed = re.sub(r"^```(?:python)?\s*|\s*```$", "", raw, flags=re.MULTILINE).strip()
    with open(path, "w", encoding="utf-8") as f:
        f.write(fixed + "\n")

def run_tests():
    return subprocess.run(["pytest", "-q"], capture_output=True, text=True)

# Attempt 1
for path in matched_files:
    patch_file(path)

result = run_tests()

# Attempt 2 (self-heal if tests failed)
if result.returncode != 0:
    print("Tests failed on attempt 1; retrying with traceback...")
    traceback_text = (result.stdout + "\n" + result.stderr).strip()
    for path in matched_files:
        patch_file(path, feedback=traceback_text)
    result = run_tests()

# Exit with test status so the PR only opens if tests pass
if result.returncode != 0:
    print(result.stdout + "\n" + result.stderr)
    raise SystemExit(1)

print(f"Verified {len(matched_files)} file(s): {', '.join(matched_files)}")
