from fastapi import FastAPI, HTTPException
from models import Invoice
from fastapi.middleware.cors import CORSMiddleware

from service import (
    get_invoice, 
    get_all_invoices
)

app = FastAPI()

# Allow the browser page (day6/basic.html) to call this API from another origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev only: restrict to your page's origin in production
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
# CORS error is resolved by adding the following code to the main.py file
@app.get("/invoices")
def read_invoices():
    return get_all_invoices()