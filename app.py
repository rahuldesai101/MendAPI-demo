# Customer's app using an old, deprecated Stripe API call
def charge_customer(amount_cents):
    return stripe.Charge.create(
        amount=amount_cents,
        currency="usd",
        source="tok_visa"
    )
