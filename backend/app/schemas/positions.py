from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class PositionCreate(BaseModel):
    position_name: str
    base_hourly_rate: Decimal
    
class PositionAdminUpdate(BaseModel):
    base_hourly_rate: Optional[Decimal] = None
    
class PositionOut(BaseModel):
    id: int
    position_name: str
    base_hourly_rate: Decimal
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True