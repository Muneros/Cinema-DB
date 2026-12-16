from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Numeric
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class Customer(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "customers"
    
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False)
    phone: Mapped[str] = mapped_column(String(63), nullable=False)
    birth_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    registration_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    total_spent: Mapped[Decimal] = mapped_column(Numeric(9, 2), nullable=False) 
       
    tickets: Mapped[list["Ticket"]] = relationship("Ticket", back_populates="customer", default_factory=list)
    memberships: Mapped[list["Membership"]] = relationship("Membership", back_populates="customer", default_factory=list)