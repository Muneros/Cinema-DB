from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Numeric, Integer, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class Screening(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "screenings"
    
    screening_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    base_price: Mapped[Decimal] = mapped_column(Numeric(7, 2), nullable=False) 
    screening_type: Mapped[str] = mapped_column(String(127), nullable=False)
    available_seats: Mapped[int] = mapped_column(Integer, nullable=False)

    # Relacje
    movie_id : Mapped[int] = mapped_column(ForeignKey("movies.id"), nullable=False)
    # POPRAWKA: W modelu Movie pole nazywa się 'screenings', nie 'movies'
    movie: Mapped["Movie"] = relationship("Movie", back_populates="screenings", init=False)
    
    room_id : Mapped[int] = mapped_column(ForeignKey("screening_rooms.id"), nullable=False)
    room: Mapped["ScreeningRoom"] = relationship("ScreeningRoom", back_populates="screenings", init=False)
    
    tickets: Mapped[list["Ticket"]] = relationship("Ticket", back_populates="screening", default_factory=list)