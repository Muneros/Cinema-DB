from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from decimal import Decimal

class Position(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "positions"
    
    position_name: Mapped[str] = mapped_column(String(127), nullable=False)
    base_hourly_rate: Mapped[Decimal] = mapped_column(Numeric(7, 2), nullable=False)
    
    # Używamy stringa "Employee" zamiast klasy
    employees: Mapped[list["Employee"]] = relationship("Employee", back_populates="position", default_factory=list)