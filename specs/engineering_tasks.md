# Engineering Tasks — Task Management API

> Jira-style breakdown derived from `task_management_spec.md` and `backend_rules.md`

---

## EPIC: TM-0 — Project Foundation

**Summary:** Set up the project skeleton, tooling, and infrastructure before feature work begins.  
**Dependencies:** None — must be completed first.

---

### TM-1 — Project Scaffolding & Configuration

**Type:** Task  
**Priority:** P0  
**Estimate:** 2 points  
**Dependencies:** None

**Description:**  
Initialize the project structure following the modular folder layout required by engineering standards.

**Subtasks:**
- TM-1.1 — Create `pyproject.toml` / `requirements.txt` with FastAPI, SQLite (aiosqlite), Pydantic, pytest, httpx
- TM-1.2 — Create modular folder structure:
  ```
  app/
    api/routes/
    models/
    schemas/
    services/
    repositories/
    db/
  tests/
  ```
- TM-1.3 — Configure `main.py` with FastAPI app instance and router registration
- TM-1.4 — Add `.gitignore`, `README.md` with setup instructions

**Acceptance Criteria:**
- [ ] `uvicorn app.main:app` starts without errors
- [ ] Folder structure matches the modular layout
- [ ] All dependencies installable via `pip install -r requirements.txt`

---

### TM-2 — Database Setup & Migrations

**Type:** Task  
**Priority:** P0  
**Estimate:** 2 points  
**Dependencies:** TM-1

**Description:**  
Configure SQLite with async support and define the database initialization lifecycle.

**Subtasks:**
- TM-2.1 — Configure `aiosqlite` + `databases` or `SQLAlchemy` async engine pointing to `tasks.db`
- TM-2.2 — Create `app/db/database.py` with connection setup and `get_db` dependency
- TM-2.3 — Create `app/db/init_db.py` to run schema creation on startup
- TM-2.4 — Hook `init_db` into FastAPI `lifespan` event

**Acceptance Criteria:**
- [ ] `tasks.db` is created automatically on first run
- [ ] `get_db` dependency is injectable in route handlers
- [ ] Database connection closes cleanly on shutdown

---

## EPIC: TM-3 — Data Layer

**Summary:** Define Pydantic schemas and database models, then implement the repository layer.  
**Dependencies:** TM-2

---

### TM-3 — Task Model & Pydantic Schemas

**Type:** Task  
**Priority:** P1  
**Estimate:** 2 points  
**Dependencies:** TM-2

**Description:**  
Define the `Task` database model and all Pydantic request/response schemas.

**Subtasks:**
- TM-3.1 — Define `Task` DB model in `app/models/task.py` with fields:
  - `id` (int, PK, autoincrement)
  - `title` (str, required)
  - `description` (str, optional)
  - `status` (enum: `todo` | `in_progress` | `completed`)
  - `assigned_to` (str, optional)
  - `created_at` (datetime)
  - `updated_at` (datetime)
- TM-3.2 — Define Pydantic schemas in `app/schemas/task.py`:
  - `TaskCreate` — fields for creation
  - `TaskUpdate` — all fields optional for partial update
  - `TaskAssign` — `assigned_to` field
  - `TaskResponse` — full response shape with `id`, timestamps
- TM-3.3 — Add type hints to all models and schemas

**Acceptance Criteria:**
- [ ] All fields have correct types and validation rules
- [ ] `TaskResponse` serializes correctly from DB model
- [ ] Invalid payloads return 422 with descriptive errors

---

### TM-4 — Task Repository

**Type:** Task  
**Priority:** P1  
**Estimate:** 3 points  
**Dependencies:** TM-3

**Description:**  
Implement the repository pattern for all database operations on `Task`.

**Subtasks:**
- TM-4.1 — Create `app/repositories/task_repository.py` with async methods:
  - `create(task: TaskCreate) -> TaskResponse`
  - `get_by_id(task_id: int) -> TaskResponse | None`
  - `get_all() -> list[TaskResponse]`
  - `update(task_id: int, data: TaskUpdate) -> TaskResponse | None`
  - `delete(task_id: int) -> bool`
  - `assign(task_id: int, data: TaskAssign) -> TaskResponse | None`
  - `mark_completed(task_id: int) -> TaskResponse | None`
- TM-4.2 — All methods use `async/await` with the injected DB connection
- TM-4.3 — Return `None` when record not found (no exceptions for missing rows)

**Acceptance Criteria:**
- [ ] All repository methods are async
- [ ] No raw SQL leaks into service or route layers
- [ ] Returns `None` for not-found cases; caller handles 404

---

## EPIC: TM-5 — Business Logic & API Layer

**Summary:** Implement service layer and REST route handlers.  
**Dependencies:** TM-4

---

### TM-5 — Task Service

**Type:** Task  
**Priority:** P1  
**Estimate:** 2 points  
**Dependencies:** TM-4

**Description:**  
Implement business logic in the service layer, keeping routes thin.

**Subtasks:**
- TM-5.1 — Create `app/services/task_service.py` wrapping repository calls
- TM-5.2 — Add validation logic (e.g., prevent assigning to empty string, prevent re-completing a completed task)
- TM-5.3 — Raise `HTTPException` with appropriate status codes from the service layer
- TM-5.4 — All service methods are async and fully type-hinted

**Acceptance Criteria:**
- [ ] Routes delegate all logic to the service
- [ ] Business rule violations return correct HTTP status codes (400, 404, 409)
- [ ] No direct DB calls in route handlers

---

### TM-6 — REST API Routes

**Type:** Task  
**Priority:** P1  
**Estimate:** 3 points  
**Dependencies:** TM-5

**Description:**  
Implement all REST endpoints following REST conventions with async handlers.

**Subtasks:**
- TM-6.1 — Create `app/api/routes/tasks.py` with `APIRouter`
- TM-6.2 — Implement endpoints:

  | Method | Path                        | Description         |
  |--------|-----------------------------|---------------------|
  | POST   | `/tasks`                    | Create task         |
  | GET    | `/tasks`                    | List all tasks      |
  | GET    | `/tasks/{task_id}`          | Get task by ID      |
  | PUT    | `/tasks/{task_id}`          | Update task         |
  | DELETE | `/tasks/{task_id}`          | Delete task         |
  | PATCH  | `/tasks/{task_id}/assign`   | Assign task         |
  | PATCH  | `/tasks/{task_id}/complete` | Mark task completed |

- TM-6.3 — Register router in `main.py` under `/api/v1` prefix
- TM-6.4 — Use correct HTTP status codes: 201 for create, 200 for updates, 204 for delete, 404 for not found

**Acceptance Criteria:**
- [ ] All 7 endpoints respond correctly with valid payloads
- [ ] 404 returned for operations on non-existent task IDs
- [ ] Route handlers contain no business logic — only call service methods
- [ ] OpenAPI docs auto-generated at `/docs`

---

## EPIC: TM-7 — API Documentation

**Summary:** Ensure auto-generated docs are complete and accurate.  
**Dependencies:** TM-6

---

### TM-7 — OpenAPI Documentation

**Type:** Task  
**Priority:** P2  
**Estimate:** 1 point  
**Dependencies:** TM-6

**Subtasks:**
- TM-7.1 — Add `title`, `description`, `version` to FastAPI app instance
- TM-7.2 — Add docstrings to all route handlers (used by FastAPI for endpoint descriptions)
- TM-7.3 — Add response model annotations to all routes using `TaskResponse`
- TM-7.4 — Verify `/docs` (Swagger UI) and `/redoc` render all endpoints correctly

**Acceptance Criteria:**
- [ ] All endpoints visible in `/docs` with correct request/response schemas
- [ ] Each endpoint has a summary and description
- [ ] Response models match actual API responses

---

## EPIC: TM-8 — Testing

**Summary:** Full pytest coverage for repository, service, and API layers.  
**Dependencies:** TM-6

---

### TM-8 — pytest Test Suite

**Type:** Task  
**Priority:** P1  
**Estimate:** 4 points  
**Dependencies:** TM-6

**Subtasks:**
- TM-8.1 — Configure `tests/conftest.py` with async test client and in-memory SQLite test DB
- TM-8.2 — Write repository unit tests in `tests/test_task_repository.py`:
  - create, read, update, delete, assign, mark_completed
- TM-8.3 — Write service unit tests in `tests/test_task_service.py`:
  - business rule validations, error cases
- TM-8.4 — Write API integration tests in `tests/test_task_routes.py`:
  - happy path for all 7 endpoints
  - 404 cases for missing task IDs
  - 422 cases for invalid payloads
- TM-8.5 — Ensure all tests use `async` with `pytest-asyncio`

**Acceptance Criteria:**
- [ ] `pytest` runs without errors
- [ ] All 7 endpoints have at least one happy-path and one error-path test
- [ ] No tests share state (each test uses a clean DB)
- [ ] Coverage report shows ≥ 80% coverage

---

## Dependency Graph

```
TM-1 (Scaffolding)
  └── TM-2 (Database Setup)
        └── TM-3 (Models & Schemas)
              └── TM-4 (Repository)
                    └── TM-5 (Service)
                          └── TM-6 (Routes)
                                ├── TM-7 (Docs)
                                └── TM-8 (Tests)
```

## Summary Table

| Task | Description              | Estimate | Priority | Depends On |
|------|--------------------------|----------|----------|------------|
| TM-1 | Project Scaffolding      | 2 pts    | P0       | —          |
| TM-2 | Database Setup           | 2 pts    | P0       | TM-1       |
| TM-3 | Models & Schemas         | 2 pts    | P1       | TM-2       |
| TM-4 | Repository Layer         | 3 pts    | P1       | TM-3       |
| TM-5 | Service Layer            | 2 pts    | P1       | TM-4       |
| TM-6 | REST API Routes          | 3 pts    | P1       | TM-5       |
| TM-7 | API Documentation        | 1 pt     | P2       | TM-6       |
| TM-8 | pytest Test Suite        | 4 pts    | P1       | TM-6       |
| **Total** |                   | **19 pts** |        |            |
