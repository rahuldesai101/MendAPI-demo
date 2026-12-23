import glob
import os
import re
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

breaking_change = os.environ.get(
    "BREAKING_CHANGE",
    "Stripe deprecated stripe.Charge.create(). Migrate all calls to stripe.PaymentIntent.create(amount=..., currency=..., confirm=True, payment_method=...)."
)

# Scan Python files (excluding tests and the agent script itself)
candidate_files = [
    path for path in sorted(glob.glob("**/*.py", recursive=True))
    if not path.startswith("test_") and path != "mend_api.py" and path != "watch_releases.py"
]

# Pre-filter to files containing the deprecated token (or migrate all if none match)
matched_files = [
    path for path in candidate_files
    if "Charge.create" in open(path, "r", encoding="utf-8").read()
] or candidate_files

updated_files = []

for path in matched_files:
    with open(path, "r", encoding="utf-8") as f:
        original_code = f.read()

    prompt = f"""You are MendAPI, an automated API migration agent.
Breaking change notice:
{breaking_change}

Update the Python code below to fix the breaking change.
Return ONLY valid Python code. Do not include markdown fences or explanations.

File: {path}
Current code:
{original_code}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    raw = response.choices[0].message.content.strip()
    fixed_code = re.sub(r"^```(?:python)?\s*|\s*```$", "", raw, flags=re.MULTILINE).strip()

    if fixed_code != original_code:
        with open(path, "w", encoding="utf-8") as f:
            f.write(fixed_code + "\n")
        updated_files.append(path)

print("MendAPI updated files:", updated_files or "none")
