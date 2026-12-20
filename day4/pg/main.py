# add CORS middleware to allow cross-origin requests
from fastapi import FastAPI, HTTPException
from models import Invoice
from fastapi.middleware.cors import CORSMiddleware
from service import (
    get_invoice, 
    get_all_invoices,
    create_invoice as create_invoice_service
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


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

# create a new invoice
@app.post("/invoices")
def create_invoice(invoice: Invoice):
    created_invoice = create_invoice_service(invoice)
    if created_invoice is None:
        raise HTTPException(status_code=400, detail="Failed to create invoice")
    return created_invoice