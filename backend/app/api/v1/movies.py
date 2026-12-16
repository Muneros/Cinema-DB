from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, literal_column
from app.db.session import get_db
from app.db.models.tickets import Ticket
from app.db.models.screenings import Screening
from app.db.models.movies import Movie
from app.db.models.movie_genres import MovieGenre
from app.db.models.genres import Genre
from app.schemas.movies import MoviesDashboard

router = APIRouter(prefix="/movies", tags=["movies"])

@router.get("/", response_model=List[MoviesDashboard])
async def movie_dashboard(db: Session = Depends(get_db)):
    
    genre_subquery = (
        db.query(
            MovieGenre.movie_id,
            func.string_agg(Genre.genre_name, literal_column("', '")).label("genre_str")
        )
        .join(Genre, Genre.id == MovieGenre.genre_id)
        .group_by(MovieGenre.movie_id)
        .subquery()
    )

    items = (
        db.query(
            Movie.id,
            Movie.title,
            Movie.duration_minutes,
            Movie.release_date,
            Movie.ratings,
            func.coalesce(func.sum(Ticket.price_paid), 0).label("revenue"),
            func.coalesce(genre_subquery.c.genre_str, '').label("genre")
        )
        .outerjoin(Screening, Screening.movie_id == Movie.id)
        .outerjoin(Ticket, Ticket.screening_id == Screening.id)
        .outerjoin(genre_subquery, genre_subquery.c.movie_id == Movie.id)
        .group_by(
            Movie.id, 
            Movie.title, 
            Movie.duration_minutes, 
            Movie.release_date, 
            Movie.ratings,
            genre_subquery.c.genre_str  
        )
        .all()
    )
    return items