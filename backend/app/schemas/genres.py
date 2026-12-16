from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class GenreCreate(BaseModel):
    genre_name: str
    
class GenreOut(BaseModel):
    id: int
    genre_name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        
class GenreMovieDashboard:
    genre_name: str