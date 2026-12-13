invoices = [
    {"id": "INV-101", "vendor": "ABC Ltd",   "amount": 85000},
    {"id": "INV-102", "vendor": "XYZ Corp",  "amount": 142500},
    {"id": "INV-103", "vendor": "ABC Ltd",   "amount": 550000},
    {"id": "INV-104", "vendor": "Delta Ltd", "amount": 25000},
    {"id": "INV-105", "vendor": "XYZ Corp",  "amount": 47500},
    {"id": "INV-106", "vendor": "ABC Ltd",   "amount": 120000},
]


# Build the total for each vendor
total_by_vendor = {}

for invoice in invoices:
    vendor = invoice["vendor"]
    if vendor in total_by_vendor:
        total_by_vendor[vendor] = total_by_vendor[vendor] + invoice["amount"]
    else:
        total_by_vendor[vendor] = invoice["amount"]

# Print one line per vendor
for vendor in total_by_vendor:
    print(vendor, total_by_vendor[vendor])

print()

# Stretch - vendor with the highest total
top_vendor = ""
top_total = 0

for vendor in total_by_vendor:
    if total_by_vendor[vendor] > top_total:
        top_total = total_by_vendor[vendor]
        top_vendor = vendor

print("Top vendor:", top_vendor, top_total)
