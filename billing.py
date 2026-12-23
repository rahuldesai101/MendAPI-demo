# Second file with a deprecated call so MendAPI proves multi-file PRs
def retry_charge(amount_cents):
    return stripe.Charge.create(
        amount=amount_cents,
        currency="usd",
        source="tok_visa"
    )
