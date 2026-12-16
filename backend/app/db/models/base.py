from datetime import datetime
from sqlalchemy import DateTime, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, MappedAsDataclass
from sqlalchemy.sql import func

# --- ZMIANA 1: Dziedziczymy po MappedAsDataclass ---
# To sprawia, że wszystkie Twoje modele stają się Dataclasses
# i zaczynają rozumieć parametr 'default_factory=list'
class Base(MappedAsDataclass, DeclarativeBase):
    pass

class IdMixin:
    """Mixin dodający pole ID do każdego modelu"""
    # --- ZMIANA 2: init=False ---
    # ID jest generowane przez bazę, więc nie chcemy go w konstruktorze Pythona
    id: Mapped[int] = mapped_column(
        Integer, 
        primary_key=True, 
        index=True, 
        sort_order=-1,
        init=False 
    )

class CreatedUpdatedAtMixin:
    """Mixin dodający daty utworzenia i aktualizacji"""
    
    # --- ZMIANA 3: init=False ---
    # Daty generuje serwer SQL (func.now()), więc nie chcemy ich w konstruktorze
    created_at: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now(), 
        nullable=False,
        init=False
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now(), 
        onupdate=func.now(), 
        nullable=False,
        init=False
    )