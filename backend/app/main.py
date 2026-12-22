# Import narzędzia do zarządzania cyklem życia aplikacji.
from contextlib import asynccontextmanager

# Import frameworka FastAPI oraz mechanizmu obsługi CORS.
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import silnika bazy danych i funkcji inicjalizującej bazę.
from .database import engine, init_db
from .routers import health


# Zarządzanie uruchamianiem i zatrzymywaniem aplikacji.
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Inicjalizacja bazy danych przed rozpoczęciem pracy serwera.
    init_db()

    try:
        # Aplikacja jest uruchomiona i obsługuje żądania użytkowników.
        yield

    finally:
        # Zwolnienie połączeń z bazą po zatrzymaniu serwera.
        engine.dispose()


# Utworzenie głównej aplikacji FastAPI.
app = FastAPI(
    title="noclegPlus API",
    description="System obsługi hoteli i pakietów wypoczynkowych.",
    version="0.1.0",
    lifespan=lifespan,
)


# Konfiguracja CORS umożliwiająca komunikację frontendu z backendem.
app.add_middleware(
    CORSMiddleware,
    # Dozwolony adres aplikacji frontendowej.
    allow_origins=["http://localhost:5173"],
    # Dozwolone metody HTTP.
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    # Dozwolone nagłówki żądań HTTP.
    allow_headers=["Content-Type", "Authorization"],
)


# Podłączenie routera sprawdzającego stan aplikacji.
app.include_router(health.router)
