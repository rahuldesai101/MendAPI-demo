import os
from groq import Groq

# 1. Connect to Groq using your hidden secret key
client = Groq(api_key=os.environ["GROQ_API_KEY"])

# 2. Pretend we just detected a breaking change from Stripe's changelog
breaking_change = (
    "Stripe deprecated stripe.Charge.create(). "
    "Migrate all calls to stripe.PaymentIntent.create(amount=..., currency=..., confirm=True, payment_method=...)."
)

# 3. Read the customer's broken code
with open("app.py", "r") as f:
    old_code = f.read()

# 4. Ask Groq's free model to fix the code
prompt = f"""You are MendAPI, an automated API migration agent.
Breaking change notice:
{breaking_change}

Update the Python code below to fix the breaking change.
Return ONLY the updated Python code, with no markdown backticks and no explanation.

Current code:
{old_code}
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": prompt}],
    temperature=0,
)

fixed_code = response.choices[0].message.content.strip()

# 5. Overwrite app.py with the fixed code
with open("app.py", "w") as f:
    f.write(fixed_code + "\n")

print("MendAPI successfully fixed app.py!")
