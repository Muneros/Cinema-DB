from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Boolean
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin

class ScreeningRoom(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "screening_rooms"
    
    room_name: Mapped[str] = mapped_column(String(127), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False) 
    screen_type: Mapped[str] = mapped_column(String(127), nullable=False)
    has_3d: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_dolby: Mapped[bool] = mapped_column(Boolean, nullable=False)
    
    # Relacje stringowe
    screenings: Mapped[list["Screening"]] = relationship("Screening", back_populates="room", default_factory=list)
    seats: Mapped[list["Seat"]] = relationship("Seat", back_populates="room", default_factory=list)