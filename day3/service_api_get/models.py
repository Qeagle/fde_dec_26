from pydantic import BaseModel, Field
from typing import Optional

# Goal of Pydantic is to provide data validation and settings management using Python type annotations. 
# It allows you to define data models with type hints, and it automatically validates the data against those types.

class Invoice(BaseModel):
    invoice_id: str
    vendor_name: Optional[str] = Field(default=None, description="Name of the vendor")
    amount: float = Field(gt=0, description="Amount of the invoice, must be greater than zero")
    status: str = "PENDING"
