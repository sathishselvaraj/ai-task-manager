from typing import AsyncGenerator

import databases
import sqlalchemy
from app.core.config import settings

# Async database instance used throughout the app
database = databases.Database(settings.DATABASE_URL)

# SQLAlchemy metadata — tables are registered here via tables.py
metadata = sqlalchemy.MetaData()

# Synchronous engine used only for schema creation (metadata.create_all)
engine = sqlalchemy.create_engine(
    settings.DATABASE_URL.replace("sqlite+aiosqlite", "sqlite"),
    connect_args={"check_same_thread": False},
)


async def get_db() -> AsyncGenerator[databases.Database, None]:
    """
    FastAPI dependency that yields the async database connection.

    Usage in route handlers:
        db: databases.Database = Depends(get_db)
    """
    yield database
