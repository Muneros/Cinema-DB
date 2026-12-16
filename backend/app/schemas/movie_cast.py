from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class MovieCastCreate(BaseModel):
    movie_id: int
    person_id: int 
    role_name: str
    role_type: str
    
class MovieCastOut(BaseModel):
    id: int
    movie_id: int
    person_id: int 
    role_name: str
    role_type: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True