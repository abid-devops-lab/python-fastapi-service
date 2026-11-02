# ADR-001: Python Build & Runtime Tooling

## Status
Accepted

## Context
We need a Python web framework and build toolchain for a production REST API service.

## Decision
- **Framework:** FastAPI (async, auto OpenAPI docs, Pydantic validation)
- **ASGI Server:** Uvicorn (production-grade, supports graceful shutdown via SIGTERM)
- **Package Management:** pip + requirements.txt (simple, universal, CI-friendly)
- **Virtual Environment:** venv (stdlib, no extra tooling)
- **Linting:** Ruff (fast, replaces flake8 + isort + black)
- **Testing:** Pytest + httpx (FastAPI recommended test stack)

## Consequences
- requirements.txt must be kept in sync manually (no lock file like poetry.lock)
- venv must be created per-environment (not committed to Git)
- Uvicorn runs behind Nginx reverse proxy in production (never exposed directly)
