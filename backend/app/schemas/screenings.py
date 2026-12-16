from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class ScreeningAdminCreate(BaseModel):
    movie_id: int
    room_id: int
    screening_time: datetime
    base_price: Decimal
    screening_type: str
    available_seats: int
    
class ScreeningUpdate(BaseModel):
    screening_time: Optional[datetime] = None
    base_price: Optional[Decimal] = None
    
class ScreeningOut(BaseModel):
    id: int
    movie_id: int
    room_id: int
    screening_time: datetime
    base_price: Decimal
    screening_type: str
    available_seats: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        
class ScreeningMovieDashboard:
    base_price: int