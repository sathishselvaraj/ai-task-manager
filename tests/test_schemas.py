from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from app.models.task import TaskStatus
from app.schemas.task import TaskAssign, TaskCreate, TaskResponse, TaskUpdate


# ── TaskCreate ────────────────────────────────────────────────────────────────

def test_task_create_minimal() -> None:
    task = TaskCreate(title="Fix bug")
    assert task.title == "Fix bug"
    assert task.status == TaskStatus.todo
    assert task.description is None
    assert task.assigned_to is None


def test_task_create_full() -> None:
    task = TaskCreate(
        title="  Deploy service  ",
        description="Deploy to staging",
        status=TaskStatus.in_progress,
        assigned_to="  alice@example.com  ",
    )
    # Validators strip whitespace
    assert task.title == "Deploy service"
    assert task.assigned_to == "alice@example.com"
    assert task.status == TaskStatus.in_progress


def test_task_create_blank_title_raises() -> None:
    with pytest.raises(ValidationError) as exc_info:
        TaskCreate(title="   ")
    assert "blank" in str(exc_info.value).lower()


def test_task_create_empty_title_raises() -> None:
    with pytest.raises(ValidationError):
        TaskCreate(title="")


def test_task_create_blank_assigned_to_raises() -> None:
    with pytest.raises(ValidationError):
        TaskCreate(title="Valid title", assigned_to="   ")


def test_task_create_invalid_status_raises() -> None:
    with pytest.raises(ValidationError):
        TaskCreate(title="Valid title", status="unknown_status")


# ── TaskUpdate ────────────────────────────────────────────────────────────────

def test_task_update_all_optional() -> None:
    task = TaskUpdate()
    assert task.title is None
    assert task.description is None
    assert task.status is None
    assert task.assigned_to is None


def test_task_update_partial() -> None:
    task = TaskUpdate(status=TaskStatus.completed)
    assert task.status == TaskStatus.completed
    assert task.title is None


def test_task_update_blank_title_raises() -> None:
    with pytest.raises(ValidationError):
        TaskUpdate(title="   ")


# ── TaskAssign ────────────────────────────────────────────────────────────────

def test_task_assign_valid() -> None:
    assign = TaskAssign(assigned_to="  bob@example.com  ")
    assert assign.assigned_to == "bob@example.com"


def test_task_assign_blank_raises() -> None:
    with pytest.raises(ValidationError):
        TaskAssign(assigned_to="   ")


def test_task_assign_missing_raises() -> None:
    with pytest.raises(ValidationError):
        TaskAssign()


# ── TaskResponse ──────────────────────────────────────────────────────────────

def test_task_response_from_record() -> None:
    now = datetime.now(timezone.utc)
    record = {
        "id": 1,
        "title": "Test task",
        "description": "Some description",
        "status": "todo",
        "assigned_to": None,
        "created_at": now,
        "updated_at": now,
    }
    response = TaskResponse.from_record(record)
    assert response.id == 1
    assert response.title == "Test task"
    assert response.status == TaskStatus.todo
    assert response.created_at == now


def test_task_response_status_enum_values() -> None:
    """All three status values must be valid."""
    now = datetime.now(timezone.utc)
    for status in ("todo", "in_progress", "completed"):
        record = {
            "id": 1, "title": "T", "description": None,
            "status": status, "assigned_to": None,
            "created_at": now, "updated_at": now,
        }
        resp = TaskResponse.from_record(record)
        assert resp.status == TaskStatus(status)
