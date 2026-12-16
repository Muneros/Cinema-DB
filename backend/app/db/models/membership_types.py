from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric, Integer
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from decimal import Decimal

class MembershipType(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "membership_types"
    
    type_name: Mapped[str] = mapped_column(String(127), nullable=False)
    monthly_fee: Mapped[Decimal] = mapped_column(Numeric(7,2), nullable=False)
    discount_percentage: Mapped[Decimal] = mapped_column(Numeric(5,2), nullable=False)
    points_multiplier: Mapped[int] = mapped_column(Integer, nullable=False)

    # Relacja zwrotna (niezbędna dla back_populates w Membership)
    memberships: Mapped[list["Membership"]] = relationship("Membership", back_populates="membership_type", default_factory=list)