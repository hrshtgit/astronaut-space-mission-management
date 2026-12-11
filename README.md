# Astronaut Space Mission Management System

A space research organization wants to manage astronauts assigned to different space missions.

REST API built with **Python, FastAPI, SQLAlchemy 2.0 and Pydantic v2**, with a modular layered structure, full CRUD, validation and centralized exception handling.

## Project structure

```
app/
├── main.py            # App factory, lifespan (table creation), router + handler registration
├── database.py        # Engine, session factory, get_db dependency
├── models.py          # SQLAlchemy model: AstronautMission
├── schemas.py         # Pydantic Create / Update / Response schemas + enums
├── crud.py            # Data-access functions (business logic)
├── exceptions.py      # Custom exceptions + global handlers
└── routers/
    └── missions.py    # HTTP endpoints
tests/
└── test_api.py        # pytest suite (in-memory SQLite)
```

## Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/missions` | Create |
| GET | `/missions` | List all (`skip`, `limit`) |
| GET | `/missions/active` | **Retrieve all Active missions.** |
| GET | `/missions/{id}` | Get by ID |
| PUT | `/missions/{id}` | Partial update |
| DELETE | `/missions/{id}` | Delete |

## Validation & exception handling

- `mission_duration_days`: Mission duration must be greater than zero
- `mission_status` must be one of: `Planned`, `Active`, `Completed`
- Unknown mission ID → **HTTP 404** `{"detail": "Mission with ID 999 not found"}`
- Invalid payload → **HTTP 422** (Pydantic), empty update → **HTTP 400**, DB errors → **HTTP 409/500**

## Run

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the Swagger UI at http://127.0.0.1:8000/docs. By default data is stored in a local SQLite file; set `DATABASE_URL` to use another database.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/missions \
  -H "Content-Type: application/json" \
  -d '{"astronaut_name": "Shubhanshu Shukla", "astronaut_rank": "Group Captain", "mission_name": "Gaganyaan-1", "spacecraft": "Gaganyaan Orbital Module", "launch_date": "2027-03-01", "mission_duration_days": 7, "mission_status": "Planned"}'

curl http://127.0.0.1:8000/missions/active
```

## Tests

```bash
pytest -v
```
