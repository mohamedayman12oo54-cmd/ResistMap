from time import monotonic, sleep
import secrets
from uuid import uuid4

import psycopg
from psycopg import sql
import pytest

from app.cli.cluster import Cluster, LOG_POLICY

pytestmark = pytest.mark.integration


def test_dedicated_server_log_excludes_failure_canaries(dedicated_test):
    _, connect = dedicated_test
    path = Cluster().root / "logs/postgres.log"
    offset = path.stat().st_size
    nonce = secrets.token_hex(16)
    start, finish = f"resistmap_r1_start_{nonce}", f"resistmap_r1_finish_{nonce}"
    canaries = {
        name: f"synthetic_{name}_{secrets.token_hex(16)}"
        for name in ("credential", "evidence", "parameter")
    }
    foreign_key_marker = uuid4()
    canaries["foreign_key"] = str(foreign_key_marker)

    def marker(db, value):
        db.execute(sql.SQL("DO {}").format(sql.Literal(f"BEGIN RAISE LOG '{value}'; END")))

    with connect("migration") as db:
        settings = dict(db.execute(
            "SELECT name, current_setting(name) FROM unnest(%s::text[]) AS name", (list(LOG_POLICY),)
        ))
        assert settings == LOG_POLICY
        marker(db, start)
        for expected, query, values in (
            ("23514", "INSERT INTO public.users(username,password_hash,role) VALUES (%s,%s,'invalid')",
             (canaries["evidence"], canaries["credential"])),
            ("22P02", "SELECT CAST(CAST(%s AS text) AS uuid)", (canaries["parameter"],)),
            ("23503", "INSERT INTO public.sessions(id,user_id,token_hash,expires_at) "
             "VALUES (%s,%s,%s,now()+interval '1 hour')",
             (uuid4(), foreign_key_marker, canaries["credential"])),
        ):
            with pytest.raises(psycopg.Error) as failure:
                with db.transaction():
                    db.execute(query, values)
            assert failure.value.sqlstate == expected
        marker(db, finish)
        db.rollback()

    limit = 128 * 1024
    deadline = monotonic() + 5
    while True:
        with path.open("rb") as stream:
            stream.seek(offset)
            window = stream.read(limit + 1)
        if len(window) > limit:
            pytest.fail("Dedicated log verification interval exceeded its read limit")
        begin = window.find(start.encode())
        end = window.find(finish.encode())
        if 0 <= begin < end:
            break
        if monotonic() >= deadline:
            pytest.fail("Positive PostgreSQL LOG markers were not visible")
        sleep(0.05)
    interval = window[begin:end]
    leaked = [name for name, value in canaries.items() if value.encode() in interval]
    if leaked:
        pytest.fail(f"Sensitive marker categories found in PostgreSQL log: {', '.join(leaked)}", pytrace=False)
    print("PostgreSQL log interval: two LOG markers; SQLSTATE 23514, 22P02, 23503; zero canary matches")
