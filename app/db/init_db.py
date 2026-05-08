from app.db.database import database, engine, metadata


async def init_db() -> None:
    """Create all tables and connect the async database."""
    # Create tables using synchronous SQLAlchemy engine
    metadata.create_all(engine)
    # Connect the async database
    await database.connect()


async def close_db() -> None:
    """Disconnect the async database."""
    await database.disconnect()
