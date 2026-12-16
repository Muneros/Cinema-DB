from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class ConcessionItemCreate(BaseModel):
    item_name: str
    category: str
    price: Decimal
    cost: Decimal
    stock_quantity: int
    
class ConcessionItemUpdate(BaseModel):
    price: Optional[Decimal] = None
    cost: Optional[Decimal] = None
    stock_quantity: Optional[int] = None
    
class ConcessionItemOut(BaseModel):
    id: int
    item_name: str
    category: str
    price: Decimal
    cost: Decimal
    stock_quantity: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True