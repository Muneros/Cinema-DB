from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr
from typing import Optional

class TicketAdminCreate(BaseModel):
    screening_id: int
    customer_id: int
    seat_id: int
    employee_id: int
    price_paid: Decimal
    payment_method: str
    discount_applied: Decimal
    
class TicketUpdate(BaseModel):
    ticket_status: Optional[str] = None
    
class TicketOut(BaseModel):
    id: int
    screening_id: int
    customer_id: int
    seat_id: int
    employee_id: int
    purchase_time: datetime
    price_paid: Decimal
    payment_method: str
    discount_applied: Decimal
    ticket_status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        
class TicketMovieDashboard:
    id: int
    ticket_status: str
    