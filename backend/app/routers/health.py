# Import narzędzia pozwalającego na dodatkowe opisanie typu danych.
from typing import Annotated

# Import narzędzi do tworzenia routerów i obsługi zależności.
from fastapi import APIRouter, Depends
from sqlmodel import Session, select

# Import funkcji udostępniającej sesję bazy danych.
from ..database import get_session

# Utworzenie routera odpowiedzialnego za sprawdzanie stanu aplikacji.
router = APIRouter()


# Endpoint sprawdzający działanie serwera oraz połączenie z bazą danych.
@router.get("/health")
def health(session: Annotated[Session, Depends(get_session)]) -> dict[str, str]:
    """Sprawdza, czy aplikacja może wykonać zapytanie do SQLite."""

    # Wykonanie prostego zapytania sprawdzającego połączenie z bazą.
    session.exec(select(1)).one()

    # Zwrócenie informacji o poprawnym działaniu aplikacji i bazy danych.
    return {"status": "ok", "database": "ok"}
