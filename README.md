# Finance Dashboard Backend

## Tech Stack
- Python + FastAPI
- SQLite (via SQLAlchemy)

## How to Run
1. Install dependencies: `pip install fastapi uvicorn sqlalchemy`
2. Run server: `uvicorn main:app --reload`
3. Open API docs: http://localhost:8000/docs

## Roles
- viewer: Can view records
- analyst: Can view records + dashboard
- admin: Full access

## Authentication
Pass `user-id` as a header in every request.

## Assumptions
- No JWT login; user identity is passed via header for simplicity
- SQLite used for ease of setup