import json

with open('data/invoice_address.json', 'r') as f:
    data = json.load(f)
    for invoice in data:
        print(invoice['amount'])

# KeyError: 'amount'
# Data type mismatch: str + int
# invalid data / type