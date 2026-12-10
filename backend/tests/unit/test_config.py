import pytest
from pydantic import ValidationError

from app.core.config import Settings, load_settings


@pytest.mark.parametrize(("key", "value"), [
    ("app_env", "production"), ("data_mode", "real"), ("ml_enabled", True),
    ("external_disclosure_enabled", True), ("trust_proxy_headers", True),
    ("api_bind_host", "0.0.0.0"), ("api_workers", 2), ("db_pool_size", 6),
    ("db_connect_timeout_seconds", 0), ("db_lock_timeout_ms", 12000),
    ("db_statement_timeout_ms", 0), ("db_idle_in_tx_timeout_ms", 0),
    ("db_max_overflow", 1), ("allowed_origins", ["*"]),
    ("allowed_origins", ["http://localhost:8000/"]),
    ("allowed_origins", ["https://attacker.invalid"]),
    ("allowed_origins", ["http://localhost:0"]),
    ("csrf_hmac_key", "private-canary"),
    ("database_url", "postgresql+psycopg://postgres:private-canary@127.0.0.1:5432/resistmap_test"),
    ("database_url", "postgresql+psycopg://rm_test_runtime:private-canary@198.51.100.1:5434/resistmap_test"),
])
def test_unsafe_profile_is_sanitized(local_settings, key, value):
    data = local_settings.model_dump()
    data[key] = value
    with pytest.raises(ValidationError) as caught:
        Settings(**data)
    assert "private-canary" not in str(caught.value)


def test_missing_secret_fails(monkeypatch):
    for name in ("DATABASE_URL", "CSRF_HMAC_KEY", "DB_SYSTEM_IDENTIFIER", "ALLOWED_ORIGINS"):
        monkeypatch.delenv(name, raising=False)
    with pytest.raises(RuntimeError, match="Invalid ResistMap runtime configuration"):
        load_settings()
