import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient) -> None:
    """Confirm the app starts and DB initialises without errors."""
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data


@pytest.mark.asyncio
async def test_tasks_table_exists(setup_test_db) -> None:
    """Confirm the tasks table was created in the test DB."""
    from app.db.tables import tasks_table
    from app.db.database import metadata

    assert "tasks" in metadata.tables
    columns = {col.name for col in tasks_table.columns}
    assert columns == {"id", "title", "description", "status", "assigned_to", "created_at", "updated_at"}
