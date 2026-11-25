import os
import shutil
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


def _resolve_default_db_url() -> str:
    # In serverless / Lambda / Vercel, the filesystem outside /tmp is read-only
    is_serverless = bool(
        os.environ.get("VERCEL")
        or os.environ.get("VERCEL_ENV")
        or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
        or os.environ.get("LAMBDA_TASK_ROOT")
    )

    env_url = os.environ.get("DATABASE_URL")
    if is_serverless:
        # If user provided a remote cloud DB (Postgres/MySQL), respect it
        if env_url and not env_url.startswith("sqlite") and "/Users/" not in env_url:
            return env_url

        tmp_db = Path("/tmp/research.db")
        if not tmp_db.exists():
            for candidate in [
                Path(__file__).resolve().parent.parent / "research.db",
                Path(__file__).resolve().parent.parent.parent / "research.db",
                Path("research.db"),
                Path("/var/task/research.db"),
                Path("/var/task/backend/research.db"),
            ]:
                if candidate.exists():
                    try:
                        shutil.copy(str(candidate), str(tmp_db))
                        break
                    except Exception:
                        pass
        return f"sqlite:///{tmp_db}"

    if env_url and "/Users/" not in env_url:
        return env_url

    local_db = Path(__file__).resolve().parent.parent.parent / "research.db"
    return f"sqlite:///{local_db}"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(".env", "../.env"), env_file_encoding="utf-8", extra="ignore")

    database_url: str = _resolve_default_db_url()
    redis_url: str = "redis://127.0.0.1:6379"
    ml_site_id: str = "MLM"
    ml_access_token: str = ""
    ml_refresh_token: str = ""
    ml_client_id: str = ""
    ml_client_secret: str = ""

    # Security & Auth Settings
    auth_enabled: bool = True
    secret_key: str = "e98c9fc1-flamante-lab-secret-key-riviera-maya-2026-auth"
    admin_username: str = "admin"
    admin_password: str = "Admin!Riviera2026"
    admin_email: str = "admin@flamante.lab"
    token_expire_hours: int = 8
    max_login_attempts: int = 5
    lockout_duration_seconds: int = 60
    rate_limit_per_minute: int = 60


settings = Settings()
