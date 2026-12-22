# Import typu Iterator wykorzystywanego przy udostępnianiu sesji.
from collections.abc import Iterator

# Import klasy do obsługi ścieżek do plików i katalogów.
from pathlib import Path

# Import mechanizmu obsługi zdarzeń bazy danych.
from sqlalchemy import event

# Import narzędzi do obsługi bazy danych i modeli tabel.
from sqlmodel import Session, SQLModel, create_engine

# Import pakietu zawierającego modele tabel bazy danych.
from . import models  # noqa: F401

# Określenie lokalizacji pliku bazy danych w katalogu backend.
DB_PATH = Path(__file__).resolve().parents[1] / "noclegplus.db"


# Utworzenie silnika zarządzającego połączeniami z bazą SQLite.
engine = create_engine(
    f"sqlite:///{DB_PATH.as_posix()}",
    # Pozwala korzystać z połączenia w różnych wątkach aplikacji.
    connect_args={"check_same_thread": False},
)


# Włączenie obsługi kluczy obcych dla każdego nowego połączenia.
@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, _record):
    connection.execute("PRAGMA foreign_keys = ON")


# Utworzenie brakujących tabel na podstawie modeli SQLModel.
def init_db() -> None:
    SQLModel.metadata.create_all(engine)


# Udostępnienie sesji bazy danych na czas obsługi żądania.
def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        # Przekazanie sesji i zamknięcie jej po zakończeniu pracy.
        yield session
