from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class MovieCreate(BaseModel):
    title: str
    description: str
    duration_minutes: int
    release_date: datetime
    ratings: Decimal
    director_id: int
    production_cost: Decimal
    language: str
    country: str
    
class MovieUpdate(BaseModel):
    ratings: Optional[Decimal] = None
    
class MovieOut(BaseModel):
    id: int
    title: str
    description: str
    duration_minutes: int
    release_date: datetime
    ratings: Decimal
    director_id: int
    production_cost: Decimal
    language: str
    country: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        
class MoviesDashboard(BaseModel):
    id: int
    title: str
    duration_minutes: int
    release_date: datetime
    ratings: Decimal
    revenue: Decimal
    genre: Optional[str] = "No Genre"  

    class Config:
        from_attributes = True
    
    