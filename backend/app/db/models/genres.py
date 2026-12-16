from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin

class Genre(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "genres"
    
    genre_name: Mapped[str] = mapped_column(String(127), nullable=False)
    
    movie_genres: Mapped[list["MovieGenre"]] = relationship("MovieGenre", back_populates="genre", default_factory=list)