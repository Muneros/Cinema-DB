from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class EmployeeCreate(BaseModel):
    position_id: int
    first_name: str
    last_name: str
    email: EmailStr
    hire_date: datetime
    hourly_rate: Decimal
    
class EmployeeAdminUpdate(BaseModel):
    position_id: Optional[int] = None
    hourly_rate: Optional[Decimal] = None
    status: Optional[str] = None

class EmployeeOut(BaseModel):
    id: int
    position_id: int
    first_name: str
    last_name: str
    email: EmailStr
    hire_date: datetime
    hourly_rate: Decimal
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True