"""
Pytest fixtures shared across all test modules.

Uses FastAPI's TestClient (backed by httpx) for integration testing.
The test client does not start a real server — it calls the ASGI app
directly in-process, making tests fast and deterministic.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.routes import items


@pytest.fixture()
def client():
    """Provide a fresh test client with clean in-memory state."""
    # Reset in-memory database between tests for isolation
    items.items_db.clear()
    items._next_id = 1
    app = create_app()
    with TestClient(app) as c:
        yield c
