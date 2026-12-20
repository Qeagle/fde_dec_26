# logic - read, write, update, delete invoices

# main --> service.py --> repository.py --> data/invoices.json
           #models.py
# do all your business logic here, and call the repository methods to read/write/update/delete invoices from the JSON file
# also add exception handling for the repository methods, and return appropriate error messages to the controller
    
import repository
from models import Invoice

# get a single invoice by id
def get_invoice(invoice_id):
    try:
        invoice = repository.read_invoice(invoice_id)
        if invoice is None:
            return None
        #** --> unpacking the dictionary into the Invoice model
        return Invoice(**invoice)
    except Exception as e:
        print(f"Error occurred while fetching invoice: {e}")
        return None

# get all invoices
def get_all_invoices():
    try:
        invoices = repository.read_invoices()
        print(f"Fetched {len(invoices)} invoices from the repository.")
        print(invoices)
        return [Invoice(**invoice) for invoice in invoices]
    except Exception as e:
        print(f"Error occurred while fetching all invoices: {e}")
        return []

def create_invoice(invoice: Invoice):
    try:
        # repository already returns the Invoice object (or None on failure)
        return repository.create_invoice(invoice)
    except Exception as e:
        print(f"Error occurred while creating invoice: {e}")
        return None