import os
from dotenv import load_dotenv
from pathlib import Path

# 1. Ustalanie ścieżki do pliku .env
# (Zakładamy, że config.py jest głęboko, np. w app/core/config.py, więc parents[2] celuje w folder backend)
env_path = Path(__file__).resolve().parents[2] / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    PROJECT_NAME: str = "Cinema Database Application"
    PROJECT_VERSION: str = "1.0.0"

    # --- KLUCZOWA ZMIANA ---
    # Zamiast kleić URL z kawałków (co wymuszało PostgreSQL),
    # pobieramy gotowy connection string z pliku .env.
    # Dzięki temu zadziała ten, który ustawiłeś wcześniej (mssql+pyodbc://...)
    DATABASE_URL: str = os.getenv("DATABASE_URL")

settings = Settings()