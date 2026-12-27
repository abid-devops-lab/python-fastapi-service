"""
Application configuration via environment variables (12-Factor App, Factor III).

In production, environment variables are injected by:
  - systemd EnvironmentFile (bare server)
  - Docker --env-file or Compose env_file
  - Kubernetes ConfigMap/Secret mounted as env vars

Never hardcode secrets or environment-specific values in code.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "python-fastapi-service"
    app_version: str = "0.1.0"
    environment: str = "development"  # development | staging | production
    debug: bool = False
    host: str = "127.0.0.1"
    port: int = 8000
    log_level: str = "info"  # debug | info | warning | error
    allowed_origins: str = "*"

    model_config = {"env_prefix": "APP_", "env_file": ".env", "extra": "ignore"}


settings = Settings()
