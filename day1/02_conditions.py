amount = 142500

if amount > 500000:
    approver = "Finance Controller"
elif amount > 100000:
    approver = "Manager"
else:
    approver = "Standard"

print(approver)
