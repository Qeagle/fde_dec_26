# Only business logic for approvals
import json

# resolved from this file, so it works no matter where the server is started from
INVOICES_FILE = "data/invoices.json"

# determine the approval status based on the invoice amount
def determine_approval(amount: float) -> str:
    if amount < 25000:
        return "STANDARD"
    if amount <= 100000:
        return "MANAGER_REVIEW"
    return "FINANCE_REVIEW"

# approval function that uses the determine_approval function
def approve_invoice(invoice):
    if not invoice.get("vendor_name"):
        return "INVALID"
    return determine_approval(invoice["amount"])

def get_invoice(invoice_id: str):
    with open(INVOICES_FILE) as f:
        invoices = json.load(f)

    for invoice in invoices:
        if invoice["invoice_id"] == invoice_id:
            return invoice
    return None

def save_invoice(invoice):
    with open(INVOICES_FILE, "r+") as f:
        invoices = json.load(f)
        invoices.append(invoice)
        f.seek(0)
        json.dump(invoices, f, indent=4)
