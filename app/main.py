"""
FastAPI application entrypoint.

Production patterns:
  - Lifespan context manager for startup/shutdown hooks
    (initialize DB pools on startup, close them on shutdown)
  - Middleware ordering matters: RequestID must wrap AccessLog
    so the request ID is available in access logs
  - CORS configured via environment (locked down in production)
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.logging_config import setup_logging
from app.middleware import AccessLogMiddleware, RequestIDMiddleware
from app.routes import health, items


@asynccontextmanager
async def lifespan(application: FastAPI):
    """
    Startup and shutdown lifecycle hooks.

    Startup: Initialize resources (DB connection pools, cache clients).
    Shutdown: Gracefully close connections (drain in-flight requests).

    In production with systemd:
      - systemd sends SIGTERM to uvicorn
      - uvicorn triggers shutdown
      - this context manager's cleanup runs
      - connections are drained before process exits
    """
    logger = logging.getLogger("app.lifecycle")
    logger.info(
        "Application starting: env=%s version=%s",
        settings.environment,
        settings.app_version,
    )
    yield
    logger.info("Application shutting down gracefully")


def create_app() -> FastAPI:
    """Application factory — creates and configures the FastAPI instance."""

    # Initialize structured logging before anything else
    setup_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/docs" if settings.debug else None,  # Disable Swagger in production
        redoc_url=None,
        lifespan=lifespan,
    )

    # Middleware stack (execution order is bottom-to-top / last-added-first)
    app.add_middleware(AccessLogMiddleware)
    app.add_middleware(RequestIDMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins.split(","),
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register route modules
    app.include_router(health.router)
    app.include_router(items.router)

    return app


app = create_app()
