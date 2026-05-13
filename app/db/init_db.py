import logging

from app.db.database import database, engine, metadata

# Import tables so they register themselves on metadata before create_all
import app.db.tables  # noqa: F401

logger = logging.getLogger(__name__)


async def init_db() -> None:
    """
    Create all tables (if not exist) and open the async database connection.
    Called on application startup via FastAPI lifespan.
    """
    logger.info("Initialising database...")
    # Create tables synchronously — safe at startup before async loop is busy
    metadata.create_all(engine)
    # Open the async connection pool
    await database.connect()
    logger.info("Database ready.")


async def close_db() -> None:
    """
    Close the async database connection pool.
    Called on application shutdown via FastAPI lifespan.
    """
    await database.disconnect()
    logger.info("Database connection closed.")
