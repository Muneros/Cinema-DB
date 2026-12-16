from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class MovieGenreCreate(BaseModel):
    movie_id: int
    genre_id: int
    
class MovieGenreOut(BaseModel):
    id: int
    movie_id: int
    genre_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True