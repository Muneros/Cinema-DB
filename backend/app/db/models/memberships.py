from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Integer, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime

class Membership(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "memberships"  # <--- POPRAWKA: Unikalna nazwa tabeli
    
    start_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(String(127), nullable=False)
    loyalty_points: Mapped[int] = mapped_column(Integer, nullable=False)
    
    # Relacje
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)
    customer: Mapped["Customer"] = relationship("Customer", back_populates="memberships", init=False)
    
    membership_type_id: Mapped[int] = mapped_column(ForeignKey("membership_types.id"), nullable=False)
    membership_type: Mapped["MembershipType"] = relationship("MembershipType", back_populates="memberships", init=False)