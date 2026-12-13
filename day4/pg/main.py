from fastapi import FastAPI, HTTPException
from models import Invoice
from service import (
    get_invoice, 
    get_all_invoices
)

app = FastAPI()

# get a single invoice by id
@app.get("/invoices/{invoice_id}")
def read_invoice(invoice_id: str):
    invoice = get_invoice(invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice

# get all invoices
@app.get("/invoices")
def read_invoices():
    return get_all_invoices()