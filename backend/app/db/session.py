from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base 
from app.core.config import settings
import urllib.parse


SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL


if "TrustServerCertificate" not in SQLALCHEMY_DATABASE_URL:
    if "?" in SQLALCHEMY_DATABASE_URL:
        SQLALCHEMY_DATABASE_URL += "&TrustServerCertificate=yes"
    else:
        SQLALCHEMY_DATABASE_URL += "?TrustServerCertificate=yes"

print("Database URL is ", SQLALCHEMY_DATABASE_URL)


engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
