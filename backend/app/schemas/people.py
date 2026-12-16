from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class PersonCreate(BaseModel):
    first_name: str
    last_name: str
    birth_date: datetime
    nationality: str
    
class PersonUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birth_date: Optional[datetime] = None
    nationality: Optional[str] = None
    
class PersonOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    birth_date: datetime
    nationality: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True