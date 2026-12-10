"""Exercise the real loopback app and a restart of only the guarded test cluster."""
import argparse
import json
import socket
import subprocess
import sys
from time import monotonic, sleep
from uuid import uuid4

import httpx

from app.cli.cluster import Cluster
from app.core.config import DB_PORT, HOST, load_settings
from app.core.database import verify_target


def wait_for(client, process, endpoint, expected):
    deadline = monotonic() + 20
    while process.poll() is None and monotonic() < deadline:
        try:
            response = client.get(f"/api/v1/health/{endpoint}")
            if response.status_code == expected:
                request_id = response.headers["X-Request-ID"]
                assert response.headers["Cache-Control"] == "no-store"
                assert response.headers["X-Content-Type-Options"] == "nosniff"
                if expected == 200:
                    assert response.json() == {"status": "ok"}
                else:
                    assert response.json() == {
                        "code": "DEPENDENCY_UNAVAILABLE", "message": "Core dependency unavailable",
                        "request_id": request_id, "details": [],
                    }
                print(f"Real HTTP {endpoint}: {expected}")
                return
        except httpx.TransportError:
            pass
        sleep(0.25)
    raise RuntimeError("Expected health state was not observed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--restart-dedicated", action="store_true", required=True)
    parser.parse_args()
    cluster = Cluster()
    identity = cluster.verify_live()
    settings = load_settings(cluster.runtime / "runtime-test.env")
    if settings.db_system_identifier != identity:
        raise RuntimeError("Test settings do not identify the dedicated cluster")
    with socket.socket() as candidate:
        candidate.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        candidate.bind((HOST, settings.api_port))
    database = "resistmap_test"
    role = "rm_test_migration"
    marker = uuid4()

    def change(statement, values):
        with cluster.connect(database, role) as conn:
            verify_target(conn, database=database, role=role, system_identifier=identity)
            cursor = conn.execute(statement, values)
            return cursor.fetchone() if cursor.description else None

    change(
        "INSERT INTO public.users (id, username, password_hash, role, is_active) "
        "VALUES (%s, %s, 'synthetic-inactive-login-canary', 'researcher', false)",
        (marker, f"restart-{marker.hex}"),
    )
    stopped = False
    process = None
    try:
        process = subprocess.Popen(
            [sys.executable, "-B", "-m", "app.cli.serve", "--profile", "test"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        with httpx.Client(base_url=f"http://{HOST}:{settings.api_port}", trust_env=False, timeout=5) as client:
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 200)
            cluster.stop()
            stopped = True
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 503)
            cluster.start()
            stopped = False
            if cluster.verify_live() != identity:
                raise RuntimeError("Cluster identity changed upon restart")
            assert change("SELECT id FROM public.users WHERE id=%s", (marker,)) == (marker,)
            wait_for(client, process, "ready", 200)
            print(json.dumps({"database": database, "port": DB_PORT, "restart_persistence": "PASS"}))
    finally:
        if process is not None and process.poll() is None:
            process.terminate()
            process.wait(timeout=10)
        if stopped:
            cluster.start()
        if cluster.verify_live() == identity:
            change("DELETE FROM public.users WHERE id=%s", (marker,))


if __name__ == "__main__":
    main()
