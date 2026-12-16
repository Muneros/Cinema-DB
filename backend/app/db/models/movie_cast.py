from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin

class MovieCast(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "movie_casts"
    
    role_name: Mapped[str] = mapped_column(String(127), nullable=False)
    role_type: Mapped[str] = mapped_column(String(127), nullable=False)

    # Relacje
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"), nullable=False)
    # POPRAWKA: back_populates musi wskazywać na listę 'movie_casts' w modelu Movie
    movie: Mapped["Movie"] = relationship("Movie", back_populates="movie_casts", init=False)
    
    person_id: Mapped[int] = mapped_column(ForeignKey("people.id"), nullable=False)
    # POPRAWKA: back_populates musi wskazywać na listę 'movie_casts' w modelu Person
    person: Mapped["Person"] = relationship("Person", back_populates="movie_casts", init=False)