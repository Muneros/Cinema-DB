from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class SeatAdminCreate(BaseModel):
    room_id: int
    row_letter: str
    seat_letter: str
    seat_type: str
    is_premium: bool
    
    
class SeatOut(BaseModel):
    id: int
    room_id: int
    row_letter: str
    seat_letter: str
    seat_type: str
    is_premium: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True