from pydantic import BaseModel, ValidationError, Field
from typing import Optional

class Invoice(BaseModel):
    invoice_id: str
    vendor_name: Optional[str] = None
    amount: float = Field(gt=0)
    status: str = "PENDING"

bad_invoice_data = [{
    "invoice_id": "INV-101",
    "vendor_name": "ABC Ltd",
    "amount": -100,  # Invalid amount, should be greater than zero
    "status": "PENDING"
},
{
    "invoice_id": "INV-102",
    "amount": 200,
    "status": ""
},
{
    "invoice_id": "INV-103",
    "vendor_name": "LMN Corp",
    "amount": 0,  # Invalid amount, should be greater than zero
    "status": "PENDING"
}]



for data in bad_invoice_data:
    try:
        invoice = Invoice(**data) # unpacking the dictionary into the Invoice model
        print(invoice)
    except ValidationError as e:
        print(f"Validation error for data {data}: {e}")


