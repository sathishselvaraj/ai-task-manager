import sqlalchemy
from app.db.database import metadata

# Tasks table definition — single source of truth for schema
tasks_table = sqlalchemy.Table(
    "tasks",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True, autoincrement=True),
    sqlalchemy.Column("title", sqlalchemy.String(255), nullable=False),
    sqlalchemy.Column("description", sqlalchemy.Text, nullable=True),
    sqlalchemy.Column(
        "status",
        sqlalchemy.Enum("todo", "in_progress", "completed", name="task_status"),
        nullable=False,
        default="todo",
        server_default="todo",
    ),
    sqlalchemy.Column("assigned_to", sqlalchemy.String(255), nullable=True),
    sqlalchemy.Column(
        "created_at",
        sqlalchemy.DateTime,
        nullable=False,
        server_default=sqlalchemy.func.now(),
    ),
    sqlalchemy.Column(
        "updated_at",
        sqlalchemy.DateTime,
        nullable=False,
        server_default=sqlalchemy.func.now(),
        onupdate=sqlalchemy.func.now(),
    ),
)
