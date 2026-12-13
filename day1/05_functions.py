def needs_approval(amount):
    if amount > 100000:
        return True
    return False

invoice = {
    "amount": 142500,
    "name": "ABC Ltd",
}

if needs_approval(invoice["amount"]):
    print("Send for approval")
