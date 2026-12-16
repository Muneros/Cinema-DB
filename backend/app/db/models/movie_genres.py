from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin

class MovieGenre(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "movie_genres"
    
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"), nullable=False)
    movie: Mapped["Movie"] = relationship("Movie", back_populates="movie_genres", init=False)
    
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.id"), nullable=False)
    genre: Mapped["Genre"] = relationship("Genre", back_populates="movie_genres", init=False)