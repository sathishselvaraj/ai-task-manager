import pytest
import databases
import sqlalchemy
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.db import database as db_module
from app.db.database import get_db

# In-memory SQLite for tests — isolated per session
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

test_database = databases.Database(TEST_DATABASE_URL)
test_engine = sqlalchemy.create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
)


async def override_get_db():
    """Yield the test database instead of the real one."""
    yield test_database


@pytest.fixture(scope="session", autouse=True)
def apply_db_override():
    """Override the get_db dependency for all tests."""
    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()


@pytest.fixture(scope="function", autouse=True)
async def setup_test_db():
    """Create tables, run test, then drop tables for isolation."""
    from app.db.database import metadata
    import app.db.tables  # noqa: F401 — ensure tables are registered

    metadata.create_all(test_engine)
    await test_database.connect()
    yield
    await test_database.disconnect()
    metadata.drop_all(test_engine)


@pytest.fixture
async def client() -> AsyncClient:
    """Async HTTP test client."""
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac
