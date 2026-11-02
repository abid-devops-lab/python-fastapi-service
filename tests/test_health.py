"""Tests for health check and metrics endpoints."""


def test_health_returns_200(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data
    assert "version" in data
    assert "environment" in data


def test_health_contains_version(client):
    response = client.get("/health")
    data = response.json()
    assert data["version"] == "0.1.0"


def test_metrics_returns_200(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "total_requests" in data
    assert "total_items" in data
    assert "uptime_seconds" in data


def test_response_contains_request_id(client):
    """Every response must include X-Request-ID for tracing."""
    response = client.get("/health")
    assert "x-request-id" in response.headers
