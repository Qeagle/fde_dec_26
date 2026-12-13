from service import approve_invoice, get_invoice, save_invoice
from fastapi import FastAPI, HTTPException
from models import Invoice

app = FastAPI()

@app.post("/approve-invoice/")
async def approve_invoice_endpoint(invoice: Invoice):
    approval_status = approve_invoice(invoice.dict())
    return {"invoice_id": invoice.invoice_id, "approval_status": approval_status}


@app.get("/invoice/{invoice_id}")
async def get_invoice_endpoint(invoice_id: str):
    invoice = get_invoice(invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found")
    return invoice

@app.post("/invoice/")
async def create_invoice_endpoint(invoice: Invoice):
    save_invoice(invoice.dict())
    return {"message": "Invoice created successfully", "invoice_id": invoice.invoice_id}

