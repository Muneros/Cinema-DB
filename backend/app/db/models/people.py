from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)
from sqlalchemy import String, DateTime, Numeric, Integer, CheckConstraint, ForeignKey
from sqlalchemy.orm import relationship
from app.db.models.base import Base, IdMixin, CreatedUpdatedAtMixin
from datetime import datetime

class Person(Base, IdMixin, CreatedUpdatedAtMixin):
    __tablename__ = "people"
    
    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False)
    birth_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    nationality: Mapped[str] = mapped_column(String(127), nullable=False)   
    directed_movies: Mapped[list["Movie"]] = relationship(back_populates="director", default_factory=list)
    movie_casts: Mapped[list["MovieCast"]] = relationship(back_populates="person", default_factory=list)