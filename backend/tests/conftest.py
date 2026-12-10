from contextlib import contextmanager
import secrets

import pytest
from sqlalchemy.engine import make_url

from app.cli.cluster import Cluster
from app.core.config import Settings, load_settings
from app.core.database import verify_target


@pytest.fixture
def local_settings():
    return Settings(
        database_url=f"postgresql+psycopg://rm_test_runtime:{secrets.token_hex(32)}@127.0.0.1:5434/resistmap_test",
        db_system_identifier="1234567890123456789", csrf_hmac_key=secrets.token_hex(32),
        allowed_origins=["http://127.0.0.1:8000"],
    )


@pytest.fixture(scope="session")
def dedicated_test():
    cluster = Cluster()
    identifier = cluster.verify_live()
    settings = load_settings(cluster.runtime / "runtime-test.env")
    url = make_url(settings.database_url.get_secret_value())
    if (
        url.database != "resistmap_test" or url.username != "rm_test_runtime"
        or settings.db_system_identifier != identifier
    ):
        pytest.fail("Disposable test target did not verify")

    @contextmanager
    def connect(role):
        user = f"rm_test_{role}"
        with cluster.connect("resistmap_test", user) as connection:
            verify_target(connection, database="resistmap_test", role=user, system_identifier=identifier)
            yield connection

    return settings, connect
