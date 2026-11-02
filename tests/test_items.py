"""Tests for Items CRUD API."""


def test_list_items_empty(client):
    response = client.get("/api/v1/items")
    assert response.status_code == 200
    assert response.json() == []


def test_create_item(client):
    payload = {"name": "Widget", "description": "Test widget", "price": 9.99}
    response = client.post("/api/v1/items", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Widget"
    assert data["price"] == 9.99


def test_get_item(client):
    client.post("/api/v1/items", json={"name": "W", "price": 1.0})
    response = client.get("/api/v1/items/1")
    assert response.status_code == 200
    assert response.json()["name"] == "W"


def test_get_item_not_found(client):
    response = client.get("/api/v1/items/999")
    assert response.status_code == 404


def test_update_item(client):
    client.post("/api/v1/items", json={"name": "Old", "price": 1.0})
    response = client.put(
        "/api/v1/items/1", json={"name": "New", "price": 2.0}
    )
    assert response.status_code == 200
    assert response.json()["name"] == "New"


def test_delete_item(client):
    client.post("/api/v1/items", json={"name": "Gone", "price": 1.0})
    response = client.delete("/api/v1/items/1")
    assert response.status_code == 204
    # Verify deleted
    response = client.get("/api/v1/items/1")
    assert response.status_code == 404


def test_create_item_validation_error(client):
    """Price must be > 0, name must not be empty."""
    response = client.post("/api/v1/items", json={"name": "", "price": -5})
    assert response.status_code == 422
