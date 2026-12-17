"""Connect offline operations only to the verified dedicated role and database."""
from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.pool import NullPool

from app.cli.cluster import Cluster
from app.core.config import DATABASES
from app.core.database import verify_target


@contextmanager
def engine_for(profile, identity, *, cluster=None):
    if identity not in {"migration", "import"}:
        raise ValueError("Unsupported evidence identity")
    if cluster is None:
        cluster = Cluster()
    system_identifier = cluster.verify_live(announce=False)
    database = DATABASES[profile]
    role = f"rm_{profile}_{identity}"

    def connect():
        connection = cluster.connect(database, role)
        try:
            verify_target(connection, database=database, role=role, system_identifier=system_identifier)
            connection.rollback()
            return connection
        except BaseException:
            connection.close()
            raise

    engine = create_engine("postgresql+psycopg://", creator=connect, poolclass=NullPool, hide_parameters=True)
    try:
        yield engine
    finally:
        engine.dispose()
