from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric, Integer
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from decimal import Decimal

class ConcessionItem(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "concession_items"
    
    item_name: Mapped[str] = mapped_column(String(127), nullable=False)
    category: Mapped[str] = mapped_column(String(127), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(7,2), nullable=False)
    cost: Mapped[Decimal] = mapped_column(Numeric(7,2), nullable=False)
    stock_quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    
    concession_sales: Mapped[list["ConcessionSale"]] = relationship("ConcessionSale", back_populates="item", default_factory=list)