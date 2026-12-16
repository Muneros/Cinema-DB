from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.movies import router as movie_router

app = FastAPI()



#app.include_router(users.router)

origins = [
    "http://localhost:3000", 
    "http://localhost:5173", 
    "http://localhost:8000",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(movie_router)

