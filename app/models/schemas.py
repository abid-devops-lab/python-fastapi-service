"""
Pydantic models for request validation and response serialization.

Why Pydantic models matter in production:
  - Automatic input validation (rejects malformed requests with 422)
  - Type-safe serialization (consistent JSON responses)
  - Auto-generated OpenAPI/Swagger documentation
  - Prevents injection attacks by validating field types and constraints
"""

from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    """Request body for creating an item."""

    name: str = Field(..., min_length=1, max_length=100, examples=["Widget A"])
    description: str = Field(
        default="", max_length=500, examples=["A production widget"]
    )
    price: float = Field(..., gt=0, examples=[29.99])


class ItemResponse(BaseModel):
    """Response body for an item."""

    id: int
    name: str
    description: str
    price: float


class HealthResponse(BaseModel):
    """Response body for health check endpoint."""

    status: str = Field(examples=["healthy"])
    environment: str
    version: str
    uptime_seconds: float


class MetricsResponse(BaseModel):
    """Response body for basic application metrics."""

    total_requests: int
    total_items: int
    uptime_seconds: float
