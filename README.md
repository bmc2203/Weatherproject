# Weather Search — Django REST + Frontend (Coding Challenge)

This repository is a ready-to-run project implementing a weather search service (backend + frontend) as requested.

## Features
- Backend: Django + Django REST Framework serving `/api/weather/?city=CityName`.
- Vendor API: [OpenWeatherMap Current Weather API](https://openweathermap.org/current) (configurable via `.env`).
- Caching: in-memory TTL LRU cache (cachetools) with configurable TTL and max entries.
- Frontend: Single-page app (HTML/CSS/JS) that searches by city name, shows rich weather details and the raw API response.
- Runs locally. No cloud dependency. API key required for vendor calls.



## Requirements
- Python 3.8+
- pip
- Virtualenv recommended 
 
## Quick Setup

1. **Unzip the project folder** to your preferred location.

2. **Create and activate a virtual environment**:

   **Linux/macOS:**
   ```bash
   python -m venv venv
   source venv/bin/activate
## Quick Setup (Windows)

1. Unzip the project folder to a location you prefer.

2. Create and activate a virtual environment:

3. Install dependencies
pip install -r requirements.txt

 4. Copy example env file
copy .env.example .env

 5. Edit .env to add your OPENWEATHER_API_KEY before running the next command
    (open .env in a text editor and set your API key)

 6. Apply database migrations
python manage.py migrate

 7. Start the development server
python manage.py runserver

 8. Open your browser and go to:
    http://127.0.0.1:8000/frontend/



## API
- `GET /api/weather/?city={city name}`
  - Responses:
    - `200 OK` JSON with `cached` flag, `source` (vendor / cache), `queried_city`, `interesting` summary fields, and `vendor_response` (raw vendor JSON).
    - `400` if `city` missing.
    - `502` if vendor API returns error.

## Caching behavior
- In-memory TTL LRU cache using `cachetools.TTLCache`.
- Configurable via `CACHE_MAXSIZE` and `CACHE_TTL_SECONDS` in `.env`.

## Notes
- Code organized for extensibility: api app separates vendor client, caching, serializers, and views.
- Error handling for common cases and vendor errors.
- Frontend demonstrates a polished UI with cards, icons, and raw response panel.


