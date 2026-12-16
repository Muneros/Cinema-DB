from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Boolean
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin

class Seat(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "seats"
    
    row_letter: Mapped[str] = mapped_column(String(7), nullable=False)
    seat_letter: Mapped[str] = mapped_column(String(7), nullable=False) 
    seat_type: Mapped[str] = mapped_column(String(127), nullable=False)
    is_premium: Mapped[bool] = mapped_column(Boolean, nullable=False)
    
    # Relacje
    room_id : Mapped[int] = mapped_column(ForeignKey("screening_rooms.id"), nullable=False)
    # POPRAWKA: W ScreeningRoom lista nazywa się 'seats'
    room: Mapped["ScreeningRoom"] = relationship("ScreeningRoom", back_populates="seats", init=False)
    
    # DODANO: Relacja zwrotna do biletów (Ticket ma back_populates="seat")
    tickets: Mapped[list["Ticket"]] = relationship("Ticket", back_populates="seat", default_factory=list)