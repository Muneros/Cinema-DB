from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class MembershipTypeAdminCreate(BaseModel):
    type_name: str
    monthly_fee: str
    discount_percentage: Decimal
    points_multiplier: int
    
class MembershipTypeOut(BaseModel):
    id: int
    type_name: str
    monthly_fee: str
    discount_percentage: Decimal
    points_multiplier: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True