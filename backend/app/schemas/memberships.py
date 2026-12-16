from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class MembershipAdminCreate(BaseModel):
    customer_id: int
    membership_type_id: int
    end_date: datetime
    status: str
    loyalty_points: int
    
class MembershipAdminUpdate(BaseModel):
    end_date: Optional[datetime] = None
    status: Optional[str] = None
    loyalty_points: Optional[int] = None
    
class MembershipOut(BaseModel):
    id: int
    customer_id: int
    membership_type_id: int
    start_date: datetime
    end_date: datetime
    status: str
    loyalty_points: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True