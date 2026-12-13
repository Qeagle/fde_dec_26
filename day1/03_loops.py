invoices = [
    {"id": "INV-101", "amount": 85000},
    {"id": "INV-102", "amount": 142500},
]

# visit every invoice, one at a time
for invoice in invoices:
    if invoice["amount"] > 100000:
        print(invoice)
