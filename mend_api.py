import os
import re
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

# Accept a dynamic breaking change notice (or use the default Stripe one)
breaking_change = os.environ.get(
    "BREAKING_CHANGE",
    "Stripe deprecated stripe.Charge.create(). Migrate all calls to stripe.PaymentIntent.create(amount=..., currency=..., confirm=True, payment_method=...)."
)

with open("app.py", "r") as f:
    old_code = f.read()

prompt = f"""You are MendAPI, an automated API migration agent.
Breaking change notice:
{breaking_change}

Update the Python code below to fix the breaking change.
Return ONLY valid Python code. Do not include markdown fences or explanations.

Current code:
{old_code}
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": prompt}],
    temperature=0,
)

raw = response.choices[0].message.content.strip()
# Strip markdown code fences if the model ever includes them
fixed_code = re.sub(r"^```(?:python)?\s*|\s*```$", "", raw, flags=re.MULTILINE).strip()

with open("app.py", "w") as f:
    f.write(fixed_code + "\n")

print("MendAPI successfully updated app.py!")
