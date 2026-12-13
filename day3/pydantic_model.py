from pydantic import BaseModel, Field
from typing import Optional

# Goal of Pydantic is to provide data validation and settings management using Python type annotations. 
# It allows you to define data models with type hints, and it automatically validates the data against those types.

class Invoice(BaseModel):
    invoice_id: str
    vendor_name: Optional[str] = Field(default=None, description="Name of the vendor")
    amount: float = Field(gt=0, description="Amount of the invoice, must be greater than zero")
    status: str = "PENDING"
    address: Address

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip: str

invoice = Invoice(
    invoice_id="INV-101",
    vendor_name="ABC Ltd",
    amount="-100",
    status="PENDING",
    address=Address(
        street="123 Main St",
        city="New York",
        state="NY",
        zip="10001"
    )
)

print(invoice)
