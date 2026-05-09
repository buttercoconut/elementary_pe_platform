# Elementary PE Platform Backend

## Overview
This backend provides a minimal FastAPI application that exposes two main resources:

* **Activities** – Represent physical‑education activities performed by users.
* **Scores** – Calculated scores for each activity.

The code is intentionally lightweight so that it can be run in a constrained environment such as Termux. It uses an async PostgreSQL connection via `asyncpg` and SQLAlchemy 2.0.

## Running the API
```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`. Swagger UI can be accessed at `http://localhost:8000/docs`.

## Environment Variables
* `DATABASE_URL` – PostgreSQL connection string. Default: `postgresql+asyncpg://postgres:postgres@localhost:5432/pe_platform`.

## Endpoints
* `POST /activities/` – Create a new activity.
* `GET /activities/` – List activities.
* `POST /scores/` – Create a score for an activity. The score value is calculated by the service layer.
* `GET /scores/` – List scores.

## Notes
* The score calculation is a placeholder that simply counts the number of activities for a user and multiplies by 10. Replace this logic with your real algorithm.
* The database tables are created automatically on startup via `init_models()`.
