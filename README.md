# Skill Patashala

A full-stack learning platform inspired by modern course marketplaces. The app includes a FastAPI backend, a Jinja-rendered frontend, static styling, interactive lead capture, and JSON APIs for courses and webinars.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000.

## API

- `GET /api/courses` returns course catalog data.
- `GET /api/webinars` returns live webinar listings.
- `POST /api/leads` accepts `{ "name": "...", "email": "...", "interest": "..." }`.

## Tests

```bash
pytest
```
