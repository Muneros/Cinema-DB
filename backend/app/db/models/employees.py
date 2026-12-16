from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Numeric, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class Employee(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "employees"
    
    first_name: Mapped[str] = mapped_column(String(127), nullable=False)
    last_name: Mapped[str] = mapped_column(String(127), nullable=False)
    email: Mapped[str] = mapped_column(String(127), nullable=False)
    hire_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    hourly_rate: Mapped[Decimal] = mapped_column(Numeric(7,2), nullable=False)
    status: Mapped[str] = mapped_column(String(127), nullable=False)

    position_id: Mapped[int] = mapped_column(ForeignKey("positions.id"), nullable=False)
    position: Mapped["Position"] = relationship("Position", back_populates="employees", init=False)
    
    tickets: Mapped[list["Ticket"]] = relationship("Ticket", back_populates="employee", default_factory=list)
    concession_sales: Mapped[list["ConcessionSale"]] = relationship("ConcessionSale", back_populates="employee", default_factory=list)