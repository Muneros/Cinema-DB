from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, DateTime, Numeric, Integer, CheckConstraint, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime
from decimal import Decimal

class Movie(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "movies"
    
    title: Mapped[str] = mapped_column(String(127), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(Text)
    duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False) 
    release_date : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    ratings: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    production_cost : Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    language: Mapped[str] = mapped_column(String(63), nullable=False)
    country: Mapped[str] = mapped_column(String(127), nullable=False)

    # Relacje (używamy stringów "Person", "Screening" itd.)
    director_id : Mapped[int] = mapped_column(ForeignKey("people.id"), nullable=False)
    director: Mapped["Person"] = relationship("Person", back_populates="directed_movies", init=False)
    
    screenings: Mapped[list["Screening"]] = relationship("Screening", back_populates="movie", default_factory=list)
    movie_genres: Mapped[list["MovieGenre"]] = relationship("MovieGenre", back_populates="movie", default_factory=list)
    movie_casts: Mapped[list["MovieCast"]] = relationship("MovieCast", back_populates="movie", default_factory=list)

    __table_args__ = (
        CheckConstraint('ratings >= 0 AND ratings <= 100', name='ratings_range'),
    )