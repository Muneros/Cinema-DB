from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Numeric, Integer, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class Ticket(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "tickets"
    
    purchase_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    price_paid: Mapped[Decimal] = mapped_column(Numeric(7, 2), nullable=False) 
    payment_method: Mapped[str] = mapped_column(String(127), nullable=False)
    discount_applied: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    ticket_status: Mapped[str] = mapped_column(String(127), nullable=False)

    # Relacje (same stringi w Mapped["..."] i relationship("..."))
    screening_id : Mapped[int] = mapped_column(ForeignKey("screenings.id"), nullable=False)
    screening: Mapped["Screening"] = relationship("Screening", back_populates="tickets", init=False)
    
    customer_id : Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)
    customer: Mapped["Customer"] = relationship("Customer", back_populates="tickets", init=False)
    
    seat_id : Mapped[int] = mapped_column(ForeignKey("seats.id"), nullable=False)
    seat: Mapped["Seat"] = relationship("Seat", back_populates="tickets", init=False)
    
    employee_id : Mapped[int] = mapped_column(ForeignKey("employees.id"), nullable=False)
    employee: Mapped["Employee"] = relationship("Employee", back_populates="tickets", init=False)
    
    concession_sales: Mapped[list["ConcessionSale"]] = relationship("ConcessionSale", back_populates="ticket", default_factory=list)