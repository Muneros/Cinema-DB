import os
import sys
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# 1. Ustawienie ścieżek, żeby Python widział katalog 'app'
current_path = os.path.dirname(os.path.abspath(__file__))
root_path = os.path.abspath(os.path.join(current_path, '../../../'))
sys.path.insert(0, root_path)

# 2. Import ustawień z Twojego config.py (To gwarantuje spójność bazy!)
from app.core.config import settings 
from app.db.models.base import Base

# 3. Importy wszystkich modeli - to masz zrobione dobrze, zostawiamy
from app.db.models import (
    concession_items, concession_sales, customers, employees, 
    genres, membership_types, memberships, movie_cast, 
    movie_genres, movies, people, positions, screening_rooms, 
    screenings, seats, tickets
)

# Konfiguracja logowania Alembica
config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

# --- KLUCZOWA ZMIANA ---
# Zamiast budować URL ręcznie, bierzemy go z configu aplikacji.
# Nadpisujemy sqlalchemy.url w pliku alembic.ini wartością z .env
def get_url():
    return settings.DATABASE_URL

def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    """Run migrations in 'online' mode."""
    
    # Pobieramy konfigurację z pliku .ini
    configuration = config.get_section(config.config_ini_section)
    
    # I PODMIENIAMY URL na ten z naszego config.py / .env
    configuration["sqlalchemy.url"] = get_url()
    
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()