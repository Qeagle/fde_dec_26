import json

with open('data/invoice_address.json', 'r') as f:
    invoices = json.load(f)
    for invoice in invoices:
        print(invoice['amount'])
        print(invoice['address']['street'])
