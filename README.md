# python-fastapi-service

Production-grade Python FastAPI REST API service.  
Part of [DevOps Academy](https://github.com/abid-devops-lab/devops-academy) — Module A1.

## Architecture

```
Client Request
       │
       ▼
   Nginx (:80)              ← Reverse proxy, TLS termination, static files
       │
       ▼
  Uvicorn (:8000)           ← ASGI server (binds to 127.0.0.1 only)
       │
       ▼
  FastAPI Application       ← Request validation, routing, business logic
       │
       ▼
  In-Memory Store           ← Replaced by PostgreSQL in Stage B
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Liveness/readiness probe |
| GET | `/metrics` | Application metrics |
| GET | `/api/v1/items` | List all items |
| POST | `/api/v1/items` | Create an item |
| GET | `/api/v1/items/{id}` | Get item by ID |
| PUT | `/api/v1/items/{id}` | Update item |
| DELETE | `/api/v1/items/{id}` | Delete item |

## Quick Start (Development)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Run Tests

```bash
source .venv/bin/activate
pytest -v
```

## Lint

```bash
ruff check app/ tests/
ruff format --check app/ tests/
```

## Production Deployment

See `deploy/` directory for:
- `fastapi.service` — systemd unit file
- `nginx.conf` — Nginx reverse proxy configuration
- `Makefile` — Build, test, deploy targets

## Environment Variables

See `.env.example` for all configuration options.

## License

MIT
