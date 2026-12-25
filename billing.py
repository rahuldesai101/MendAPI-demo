import stripe

def retry_charge(amount_cents):
    return stripe.PaymentIntent.create(
        amount=amount_cents,
        currency="usd",
        payment_method="pm_card_visa",
        confirm=True
    )
