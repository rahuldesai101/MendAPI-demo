# Customer's app using an old, deprecated Stripe API call
def charge_customer(amount_cents):
    return stripe.PaymentIntent.create(
        amount=amount_cents,
        currency="usd",
        payment_method="tok_visa",
        confirm=True
    )
