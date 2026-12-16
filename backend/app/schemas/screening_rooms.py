from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class ScreeningRoomCreate(BaseModel):
    room_name: str
    capacity: int
    screen_type: str
    has_3d: bool
    has_dolby: bool
    
class ScreeningRoomUpdate(BaseModel):
    room_name: Optional[str] = None
    capacity: Optional[int] = None
    screen_type: Optional[str] = None
    has_3d: Optional[bool] = None
    has_dolby: Optional[bool] = None
    
class ScreeningRoomOut(BaseModel):
    id: int
    room_name: str
    capacity: int
    screen_type: str
    has_3d: bool
    has_dolby: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True