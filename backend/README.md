# noclegPlus – Backend

Backend aplikacji służącej do obsługi hoteli, rezerwacji noclegów
oraz pakietów wypoczynkowych.

## 1. Wykorzystane technologie

| Technologia | Zastosowanie |
|---|---|
| Python 3.12 | Język programowania |
| FastAPI | Tworzenie i obsługa REST API |
| SQLModel | Definiowanie modeli i obsługa bazy danych |
| SQLite | Relacyjna baza danych |
| Uvicorn | Serwer aplikacji |
| Swagger UI | Interaktywna dokumentacja API |

## 2. Struktura katalogów

```text
backend/
├── app/                    # Główny kod aplikacji
│   ├── __init__.py          # Inicjalizacja pakietu aplikacji
│   ├── main.py              # Konfiguracja FastAPI i CORS
│   ├── database.py          # Konfiguracja połączenia z bazą danych
│   │
│   ├── models/              # Modele tabel bazy danych
│   │   └── __init__.py      # Rejestracja modeli SQLModel
│   │
│   ├── routers/             # Endpointy API
│   │   ├── __init__.py      # Inicjalizacja pakietu routerów
│   │   └── health.py        # Sprawdzenie działania API i bazy danych
│   │
│   └── templates/           # Szablony wiadomości e-mail
│       └── .gitkeep         # Zachowanie pustego katalogu w Git
│
├── tests/                   # Testy automatyczne backendu
│   └── .gitkeep             # Zachowanie pustego katalogu w Git
│
├── .gitignore               # Pliki pomijane przez Git
├── requirements.txt         # Lista wymaganych bibliotek
└── README.md                # Dokumentacja backendu
```

Pliki i katalogi generowane lokalnie:

```text
backend/
├── .venv/                   # Środowisko wirtualne Pythona
├── noclegplus.db            # Lokalna baza danych SQLite
└── app/
    └── __pycache__/         # Pliki tymczasowe Pythona
```

Powyższe elementy są pomijane przez Git.

## 3. Wymagania

- Python 3.12 (wersja wykorzystana podczas tworzenia backendu)
- pip
- Git

Opcjonalnie:

- Visual Studio Code
- DB Browser for SQLite

## 4. Instalacja

### 4.1. Pobranie repozytorium

```bash
git clone https://github.com/weballin-inc/noclegPlus.git
cd noclegPlus
cd backend
```

### 4.2. Utworzenie środowiska wirtualnego

Windows:

```cmd
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

### 4.3. Aktywacja środowiska wirtualnego

Windows (CMD):

```cmd
.venv\Scripts\activate.bat
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Jeżeli PowerShell blokuje wykonywanie skryptów,
można skorzystać z terminala CMD.

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4.4. Instalacja wymaganych bibliotek

```bash
python -m pip install -r requirements.txt
```

Sprawdzenie poprawności instalacji:

```bash
python -m pip check
```

## 5. Uruchomienie backendu

Polecenie należy wykonać z katalogu backend
przy aktywnym środowisku wirtualnym.

```bash
python -m uvicorn app.main:app --reload
```

Po uruchomieniu serwer jest dostępny pod adresem:

http://localhost:8000

Parametr --reload umożliwia automatyczne przeładowanie
serwera po wprowadzeniu zmian w kodzie.

Aby zatrzymać serwer, należy użyć skrótu Ctrl + C.

## 6. Dokumentacja API

| Adres | Przeznaczenie |
|---|---|
| http://localhost:8000/docs | Swagger UI |
| http://localhost:8000/redoc | ReDoc |
| http://localhost:8000/openapi.json | Specyfikacja OpenAPI |
| http://localhost:8000/health | Sprawdzenie działania aplikacji |

## 7. Baza danych

Aplikacja wykorzystuje bazę danych SQLite oraz bibliotekę SQLModel.

Plik bazy danych jest tworzony automatycznie podczas
uruchamiania aplikacji w lokalizacji:

```text
backend/noclegplus.db
```

Konfiguracja bazy danych znajduje się w pliku:

```text
app/database.py
```

Najważniejsze elementy konfiguracji:

- DB_PATH – określa lokalizację pliku bazy danych.
- engine – zarządza połączeniami z bazą danych.
- enable_foreign_keys() – włącza kontrolę kluczy obcych.
- init_db() – tworzy brakujące tabele zarejestrowanych modeli.
- get_session() – udostępnia sesję bazy danych na czas żądania.

Modele tabel należy umieszczać w katalogu app/models/
oraz importować w app/models/__init__.py.

Na etapie Z-1 baza danych może być pusta.
Modele obiektów i pokoi zostaną dodane w zadaniu Z-3.

Każdy członek zespołu korzysta z własnej lokalnej bazy danych.

## 8. Konfiguracja CORS

Backend umożliwia komunikację z aplikacją frontendową
uruchomioną pod adresem:

http://localhost:5173

Dozwolone metody HTTP:

- GET
- POST
- PUT
- PATCH
- DELETE
- OPTIONS

Dodatkowe dozwolone nagłówki:

- Content-Type
- Authorization

Konfiguracja CORS znajduje się w pliku app/main.py.

## 9. Sprawdzenie działania aplikacji

### 9.1. Endpoint GET /health

Endpoint sprawdza działanie aplikacji oraz możliwość
wykonania zapytania do bazy danych SQLite.

Adres:

http://localhost:8000/health

Oczekiwany kod odpowiedzi: 200 OK.

Oczekiwana odpowiedź:

```json
{
    "status": "ok",
    "database": "ok"
}
```

### 9.2. Sprawdzenie CORS

Polecenia należy wykonać w drugim terminalu
przy uruchomionym serwerze.

Sprawdzenie dozwolonego źródła (Windows):

```cmd
curl.exe -i -X OPTIONS http://localhost:8000/health -H "Origin: http://localhost:5173" -H "Access-Control-Request-Method: GET"
```

Oczekiwany wynik: HTTP 200 OK oraz nagłówek:

```http
access-control-allow-origin: http://localhost:5173
```

Sprawdzenie niedozwolonego źródła:

```cmd
curl.exe -i -X OPTIONS http://localhost:8000/health -H "Origin: http://localhost:5174" -H "Access-Control-Request-Method: GET"
```

Oczekiwany wynik: HTTP 400 Bad Request
oraz komunikat Disallowed CORS origin.

W systemach Linux i macOS należy użyć polecenia curl
zamiast curl.exe.