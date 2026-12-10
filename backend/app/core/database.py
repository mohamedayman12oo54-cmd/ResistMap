from contextlib import contextmanager

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from app.core.config import DB_PORT, HOST, Settings

REVISION = "0001_foundation"


class DatabaseTargetError(RuntimeError):
    pass


def verify_target(connection, *, database, role, system_identifier):
    row = connection.execute(
        "SELECT current_database(), current_user, session_user, "
        "host(inet_server_addr()), inet_server_port(), system_identifier::text "
        "FROM pg_catalog.pg_control_system()"
    ).fetchone()
    if row != (database, role, role, HOST, DB_PORT, system_identifier):
        raise DatabaseTargetError("Dedicated database identity verification failed")


class Database:
    def __init__(self, settings: Settings):
        self.engine = create_engine(
            settings.database_url.get_secret_value(),
            pool_size=settings.db_pool_size,
            max_overflow=settings.db_max_overflow,
            pool_timeout=settings.db_pool_timeout_seconds,
            pool_pre_ping=True,
            hide_parameters=True,
            connect_args={
                "connect_timeout": settings.db_connect_timeout_seconds,
                "options": (
                    f"-c statement_timeout={settings.db_statement_timeout_ms} "
                    f"-c lock_timeout={settings.db_lock_timeout_ms} "
                    f"-c idle_in_transaction_session_timeout={settings.db_idle_in_tx_timeout_ms} "
                    "-c search_path=pg_catalog,public"
                ),
            },
        )

        @event.listens_for(self.engine, "connect")
        def guard(connection, _record):
            try:
                verify_target(
                    connection, database=self.engine.url.database,
                    role=self.engine.url.username,
                    system_identifier=settings.db_system_identifier,
                )
            finally:
                connection.rollback()

        self.sessions = sessionmaker(self.engine, expire_on_commit=False)

    @contextmanager
    def transaction(self):
        with self.sessions.begin() as session:
            yield session
