from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    phone: str
    birth_date: datetime
    total_spent: Decimal
    
class CustomerUpdate(BaseModel):
    total_spent: Optional[Decimal] = None
    
class CustomerAdminOut(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str
    phone: str
    birth_date: datetime
    registration_date: datetime
    total_spent: Decimal
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True