
invoices = [
    {"id": "INV-101", "vendor": "ABC Ltd",   "amount": 85000},
    {"id": "INV-102", "vendor": "XYZ Corp",  "amount": 142500},
    {"id": "INV-103", "vendor": "ABC Ltd",   "amount": 550000},
    {"id": "INV-104", "vendor": "Delta Ltd", "amount": 25000},
    {"id": "INV-105", "vendor": "XYZ Corp",  "amount": 47500},
    {"id": "INV-106", "vendor": "ABC Ltd",   "amount": 120000},
]

# Create the list BEFORE the loop so it is not reset on every pass
escalated = []

for invoice in invoices:
    if invoice["amount"] > 500000:
        invoice["approver"] = "Finance Controller"
    elif invoice["amount"] > 100000:
        invoice["approver"] = "Manager"
    else:
        invoice["approver"] = "Standard Process"

    print(invoice["id"], "->", invoice["approver"])

    if invoice["approver"] != "Standard Process":
        escalated.append(invoice["id"])

print()
print("Escalated:", escalated)
print("Count:", len(escalated))

# Stretch - the new "approver" key now lives inside each dictionary
print()
for invoice in invoices:
    print(invoice)
