from pathlib import Path
from urllib.parse import urlsplit

from pydantic import Field, SecretStr, ValidationError, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict, SettingsError
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError

HOST = "127.0.0.1"
DB_PORT = 5434
DATABASES = {"dev": "resistmap_dev", "test": "resistmap_test"}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="forbid", hide_input_in_errors=True)

    app_env: str = "local_demo"
    data_mode: str = "synthetic_only"
    ml_enabled: bool = False
    synthetic_model_python: str | None = None
    # Interpreter of the separate ML environment (ml_runner/requirements-ml.txt). Required to enable ML.
    ml_python: str = ""
    external_disclosure_enabled: bool = False
    api_bind_host: str = HOST
    api_port: int = Field(8000, ge=1024, le=65535)
    api_workers: int = 1
    trust_proxy_headers: bool = False
    database_url: SecretStr
    db_system_identifier: str = Field(pattern=r"^[0-9]{15,20}$")
    csrf_hmac_key: SecretStr
    allowed_origins: tuple[str, ...] = Field(min_length=1, max_length=8)

    cookie_name: str = "rm_session"
    cookie_path: str = "/api/v1"
    cookie_secure: bool = False
    session_ttl_seconds: int = 28800
    session_token_bytes: int = 32
    argon2_memory_kib: int = 19456
    argon2_time_cost: int = 2
    argon2_parallelism: int = 1
    max_body_bytes: int = Field(65536, ge=1, le=65536)
    max_query_bytes: int = Field(4096, ge=1, le=4096)
    max_page_size: int = 100
    default_page_size: int = 50
    max_offset: int = 1000000
    db_pool_size: int = Field(5, ge=1, le=5)
    db_max_overflow: int = 0
    db_pool_timeout_seconds: int = Field(3, ge=1, le=3)
    db_connect_timeout_seconds: int = Field(3, ge=1, le=3)
    db_statement_timeout_ms: int = Field(10000, ge=1, le=10000)
    db_lock_timeout_ms: int = Field(2000, ge=1, le=2000)
    db_idle_in_tx_timeout_ms: int = Field(15000, ge=1, le=15000)
    login_attempts_per_username_per_60s: int = 5
    login_attempts_per_ip_per_60s: int = 20
    auth_requests_per_user_per_60s: int = 120
    max_active_api_requests: int = Field(16, ge=1, le=16)
    rate_limit_max_keys: int = 10000
    ml_timeout_seconds: int = 15
    ml_max_concurrent: int = 1
    ml_max_output_bytes: int = 32768
    log_level: str = "INFO"

    @field_validator("allowed_origins")
    @classmethod
    def exact_loopback_origins(cls, origins):
        for origin in origins:
            try:
                parsed = urlsplit(origin)
                port = parsed.port
            except ValueError:
                raise ValueError("Invalid browser origin") from None
            if (
                parsed.scheme not in {"http", "https"}
                or parsed.hostname not in {HOST, "localhost"}
                or port == 0
                or origin != f"{parsed.scheme}://{parsed.hostname}"
                + (f":{port}" if port else "")
            ):
                raise ValueError("An exact loopback browser origin is required")
        return origins

    @model_validator(mode="after")
    def safe_profile(self):
        if (
            self.app_env != "local_demo"
            or self.data_mode != "synthetic_only"
            or (self.ml_enabled and not self.ml_python)
            or self.external_disclosure_enabled
            or self.api_bind_host != HOST
            or self.api_workers != 1
            or self.trust_proxy_headers
            or self.db_max_overflow != 0
            or self.db_lock_timeout_ms >= self.db_statement_timeout_ms
            or self.log_level not in {"INFO", "WARNING", "ERROR"}
            or (self.cookie_name, self.cookie_path) != ("rm_session", "/api/v1")
            or (self.session_ttl_seconds, self.session_token_bytes) != (28800, 32)
            or (self.argon2_memory_kib, self.argon2_time_cost, self.argon2_parallelism) != (19456, 2, 1)
            or (self.login_attempts_per_username_per_60s, self.login_attempts_per_ip_per_60s,
                self.auth_requests_per_user_per_60s, self.rate_limit_max_keys) != (5, 20, 120, 10000)
            or (self.default_page_size, self.max_page_size, self.max_offset) != (50, 100, 1000000)
        ):
            raise ValueError("Unsafe or incompatible local profile")
        try:
            url = make_url(self.database_url.get_secret_value())
        except (ArgumentError, ValueError, TypeError):
            raise ValueError("Invalid database endpoint") from None
        if (
            url.drivername != "postgresql+psycopg"
            or url.host != HOST
            or url.port != DB_PORT
            or url.query
            or not url.password
            or len(url.password) < 32
            or (url.database, url.username)
            not in {(db, f"rm_{profile}_runtime") for profile, db in DATABASES.items()}
        ):
            raise ValueError("Unapproved database endpoint or identity")
        secret = self.csrf_hmac_key.get_secret_value()
        if (
            len(secret) != 64
            or any(char not in "0123456789abcdef" for char in secret)
            or len(set(secret)) < 8
            or secret == url.password
        ):
            raise ValueError("An independent 32-byte CSRF key is required")
        return self


def load_settings(env_file: Path | None = None) -> Settings:
    try:
        return Settings(_env_file=env_file)
    except (ValidationError, SettingsError, ValueError, OSError):
        raise RuntimeError("Invalid ResistMap runtime configuration") from None
