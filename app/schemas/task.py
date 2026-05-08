from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.task import TaskStatus


class TaskCreate(BaseModel):
    """Payload for creating a new task."""

    title: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Title of the task",
        examples=["Fix login bug"],
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional detailed description",
        examples=["Users cannot log in with SSO credentials"],
    )
    status: TaskStatus = Field(
        default=TaskStatus.todo,
        description="Initial status of the task",
    )
    assigned_to: Optional[str] = Field(
        default=None,
        max_length=255,
        description="Username or email of the assignee",
        examples=["alice@example.com"],
    )

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("title must not be blank or whitespace only")
        return v.strip()

    @field_validator("assigned_to")
    @classmethod
    def assigned_to_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("assigned_to must not be blank or whitespace only")
        return v.strip() if v else None


class TaskUpdate(BaseModel):
    """Payload for updating an existing task — all fields optional."""

    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=255,
        description="Updated title",
    )
    description: Optional[str] = Field(
        default=None,
        description="Updated description",
    )
    status: Optional[TaskStatus] = Field(
        default=None,
        description="Updated status",
    )
    assigned_to: Optional[str] = Field(
        default=None,
        max_length=255,
        description="Updated assignee",
    )

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("title must not be blank or whitespace only")
        return v.strip() if v else None

    @field_validator("assigned_to")
    @classmethod
    def assigned_to_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and not v.strip():
            raise ValueError("assigned_to must not be blank or whitespace only")
        return v.strip() if v else None


class TaskAssign(BaseModel):
    """Payload for assigning a task to a user."""

    assigned_to: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Username or email to assign the task to",
        examples=["bob@example.com"],
    )

    @field_validator("assigned_to")
    @classmethod
    def assigned_to_must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("assigned_to must not be blank or whitespace only")
        return v.strip()


class TaskResponse(BaseModel):
    """Full task representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="Unique task identifier")
    title: str = Field(..., description="Title of the task")
    description: Optional[str] = Field(None, description="Detailed description")
    status: TaskStatus = Field(..., description="Current status")
    assigned_to: Optional[str] = Field(None, description="Assigned user")
    created_at: datetime = Field(..., description="Creation timestamp (UTC)")
    updated_at: datetime = Field(..., description="Last update timestamp (UTC)")

    @classmethod
    def from_record(cls, record: dict) -> "TaskResponse":
        """Construct a TaskResponse directly from a database row mapping."""
        return cls(
            id=record["id"],
            title=record["title"],
            description=record["description"],
            status=TaskStatus(record["status"]),
            assigned_to=record["assigned_to"],
            created_at=record["created_at"],
            updated_at=record["updated_at"],
        )
