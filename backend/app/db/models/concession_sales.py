from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, Numeric, Integer, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class ConcessionSale(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "concession_sales"
    
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(7, 2), nullable=False)
    total_price: Mapped[Decimal] = mapped_column(Numeric(7, 2), nullable=False)
    sale_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    # Relacje
    ticket_id: Mapped[int] = mapped_column(ForeignKey("tickets.id"), nullable=False)
    ticket: Mapped["Ticket"] = relationship("Ticket", back_populates="concession_sales", init=False)
    
    item_id: Mapped[int] = mapped_column(ForeignKey("concession_items.id"), nullable=False)
    item: Mapped["ConcessionItem"] = relationship("ConcessionItem", back_populates="concession_sales", init=False)
    
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id"), nullable=False)
    employee: Mapped["Employee"] = relationship("Employee", back_populates="concession_sales", init=False)