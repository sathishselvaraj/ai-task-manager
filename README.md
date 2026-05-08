# AI Task Manager

A FastAPI-based task management API with async SQLite support, following clean architecture principles.

## Tech Stack

- **FastAPI** — async REST API framework
- **SQLite + aiosqlite** — lightweight async database
- **Pydantic v2** — data validation and schemas
- **pytest + pytest-asyncio** — async test suite

## Project Structure

```
ai-task-manager/
├── app/
│   ├── api/
│   │   └── routes/          # Route handlers (thin, delegate to services)
│   ├── core/
│   │   └── config.py        # App settings via pydantic-settings
│   ├── db/
│   │   ├── database.py      # Async DB connection + get_db dependency
│   │   └── init_db.py       # Schema creation + lifecycle hooks
│   ├── models/              # SQLAlchemy table definitions
│   ├── repositories/        # Data access layer
│   ├── schemas/             # Pydantic request/response models
│   ├── services/            # Business logic
│   └── main.py              # FastAPI app entry point
├── tests/                   # pytest test suite
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn app.main:app --reload

# API docs available at
# http://localhost:8000/docs
# http://localhost:8000/redoc
```

## Running Tests

```bash
pytest
```

## Environment Variables

Create a `.env` file in the project root to override defaults:

```env
DATABASE_URL=sqlite+aiosqlite:///./tasks.db
DEBUG=false
```
