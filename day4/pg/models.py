from pydantic import BaseModel

class Invoice(BaseModel):
    invoice_id: str
    amount: float
    vendor_name: str
    status: str
    approval: str = "FINANCE_REVIEW"