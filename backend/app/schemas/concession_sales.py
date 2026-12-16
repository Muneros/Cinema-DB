from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class ConcessionSaleCreate(BaseModel):
    ticket_id: int
    item_id: int
    employee_id: int
    quantity: int
    unit_price: Decimal
    
class ConcessionItemOut(BaseModel):
    id: int
    ticket_id: int
    item_id: int
    employee_id: int
    quantity: int
    unit_price: Decimal
    total_price: Decimal
    sale_time: datetime
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True