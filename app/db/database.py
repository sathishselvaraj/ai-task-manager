import databases
import sqlalchemy
from app.core.config import settings

# Async database instance
database = databases.Database(settings.DATABASE_URL)

# SQLAlchemy metadata for schema creation
metadata = sqlalchemy.MetaData()

engine = sqlalchemy.create_engine(
    settings.DATABASE_URL.replace("sqlite+aiosqlite", "sqlite"),
    connect_args={"check_same_thread": False},
)


async def get_db() -> databases.Database:
    """Dependency that provides the async database connection."""
    return database
