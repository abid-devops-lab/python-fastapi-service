"""
Health check and metrics endpoints.

/health — Used by:
  - Load balancers (AWS ALB, Nginx upstream) to determine if this instance
    should receive traffic. Returns HTTP 200 = healthy, anything else = drain.
  - Container orchestrators (Kubernetes liveness/readiness probes)
  - Monitoring systems (Prometheus blackbox exporter, Datadog HTTP checks)

/metrics — Exposes basic application counters.
  In production, this would be a Prometheus-compatible /metrics endpoint
  (using prometheus_client library). Simplified here for learning.
"""

import time

from fastapi import APIRouter

from app.config import settings
from app.models.schemas import HealthResponse, MetricsResponse

router = APIRouter(tags=["operations"])

# Module-level start time — set once when the process starts
_start_time = time.monotonic()
# Simple in-memory request counter (replaced by Prometheus in production)
request_counter: dict[str, int] = {"total": 0}


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Liveness/readiness probe.

    In production, this would also check downstream dependencies:
      - Database connection pool status
      - Redis ping
      - Required external API reachability
    If any critical dependency is down, return 503 Service Unavailable.
    """
    return HealthResponse(
        status="healthy",
        environment=settings.environment,
        version=settings.app_version,
        uptime_seconds=round(time.monotonic() - _start_time, 2),
    )


@router.get("/metrics", response_model=MetricsResponse)
async def metrics() -> MetricsResponse:
    """Basic application metrics. In production, use prometheus_client."""
    from app.routes.items import items_db

    return MetricsResponse(
        total_requests=request_counter["total"],
        total_items=len(items_db),
        uptime_seconds=round(time.monotonic() - _start_time, 2),
    )
