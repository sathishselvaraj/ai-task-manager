from datetime import datetime
from enum import Enum
from typing import Optional


class TaskStatus(str, Enum):
    """Allowed values for task status — mirrors the DB enum."""
    todo = "todo"
    in_progress = "in_progress"
    completed = "completed"


class TaskModel:
    """
    Plain Python representation of a Task row returned from the database.
    Used internally by the repository layer to carry typed data.
    """

    def __init__(
        self,
        id: int,
        title: str,
        status: TaskStatus,
        created_at: datetime,
        updated_at: datetime,
        description: Optional[str] = None,
        assigned_to: Optional[str] = None,
    ) -> None:
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.assigned_to = assigned_to
        self.created_at = created_at
        self.updated_at = updated_at

    @classmethod
    def from_record(cls, record: dict) -> "TaskModel":
        """Construct a TaskModel from a database row mapping."""
        return cls(
            id=record["id"],
            title=record["title"],
            description=record["description"],
            status=TaskStatus(record["status"]),
            assigned_to=record["assigned_to"],
            created_at=record["created_at"],
            updated_at=record["updated_at"],
        )
