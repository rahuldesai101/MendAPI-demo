import ast

def test_no_deprecated_charge_create():
    with open("app.py", "r") as f:
        source = f.read()

    # 1. Verify the file is valid Python syntax
    ast.parse(source)

    # 2. Verify deprecated API is gone
    assert "Charge.create" not in source, "Deprecated stripe.Charge.create() still found!"

    # 3. Verify migrated API is present
    assert "PaymentIntent.create" in source, "Expected stripe.PaymentIntent.create() not found!"
