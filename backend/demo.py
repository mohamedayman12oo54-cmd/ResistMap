"""Local Windows demo. Keeps its database separate from development and tests."""
import argparse
import os
from pathlib import Path
import secrets
import socket
import sys
import threading
import time
from uuid import uuid4
import webbrowser

import uvicorn
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, select
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session
from sqlalchemy.pool import NullPool

from app.cli.accounts import change_account
from app.cli.cluster import Cluster
from app.core.config import DATABASES, HOST, Settings, load_settings
from app.core.database import verify_target
from app.main import create_app
from app.modules.access.models import User
from app.modules.access.passwords import Passwords

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend/dist-core"
URL = "http://127.0.0.1:8000/#/login"
USER = "demo-researcher"


def demo_cluster():
    # Scope LOCALAPPDATA to the launch process only, outside the source tree.
    original = os.environ["LOCALAPPDATA"]
    try:
        os.environ["LOCALAPPDATA"] = str(Path(original) / "ResistMapDemo")
        cluster = Cluster()
    finally:
        os.environ["LOCALAPPDATA"] = original
    portable_bin = ROOT / "runtime/pgsql/bin"
    if (portable_bin / "pg_ctl.exe").is_file():
        cluster.bin = portable_bin
    return cluster


def ensure_researcher(cluster):
    identity = cluster.verify_live(announce=False)
    database, role = DATABASES["dev"], "rm_dev_migration"
    password_file = cluster.runtime / "demo-password.txt"
    if not password_file.exists():
        with password_file.open("x", encoding="ascii") as out:
            out.write(secrets.token_urlsafe(15))
    password = password_file.read_text(encoding="ascii").strip()

    def connect():
        conn = cluster.connect(database, role)
        try:
            verify_target(conn, database=database, role=role, system_identifier=identity)
            conn.rollback()
            return conn
        except BaseException:
            conn.close()
            raise

    engine = create_engine("postgresql+psycopg://", creator=connect, poolclass=NullPool, hide_parameters=True)
    try:
        with Session(engine) as tx, tx.begin():
            account = tx.scalar(select(User).where(User.username == USER))
            passwords = Passwords(dummy=False)
            if account is None:
                change_account(tx, "provision", USER, role="researcher",
                               request_id=str(uuid4()), password_hash=passwords.hash(password))
            elif not account.is_active or account.role != "researcher" or not passwords.verify(account.password_hash, password):
                raise RuntimeError("Local demo account has changed. No credentials were replaced.")
    finally:
        engine.dispose()


def watch(server, stop, launch_browser):
    while not server.started and not server.should_exit:
        time.sleep(0.1)
    if launch_browser and server.started:
        webbrowser.open(URL)
    while not server.should_exit:
        if stop.exists():
            server.should_exit = True
            break
        time.sleep(0.3)


def ensure_evidence(cluster):
    """Use the repository importer only for unpublished, pinned demo releases."""
    from app.cli._evidence_db import engine_for
    from app.modules.evidence.fixtures import catalog
    from app.modules.evidence.importer import import_fixture
    from app.modules.evidence.models import DatasetRelease, ImportRun
    from app.modules.evidence.registration import register

    with engine_for("dev", "migration", cluster=cluster) as migration:
        with Session(migration) as tx, tx.begin():
            published = set(tx.execute(
                select(DatasetRelease.snapshot_key, DatasetRelease.file_sha256)
                .join(ImportRun, ImportRun.release_id == DatasetRelease.id)
                .where(ImportRun.status == "succeeded", DatasetRelease.source_kind == "synthetic")
            ).tuples())
            pending = [item for item in catalog() if (item.snapshot, item.digest) not in published]
            if not pending:
                return
            operator = "setup-" + uuid4().hex
            change_account(tx, "provision", operator, role="admin", request_id=str(uuid4()),
                           password_hash=Passwords(dummy=False).hash(secrets.token_urlsafe(40)))
            for item in pending:
                register(tx, item.key, operator, uuid4())
        try:
            with engine_for("dev", "import", cluster=cluster) as importer:
                for item in pending:
                    receipt = import_fixture(importer, item.key, operator, uuid4())
                    print(f"{item.snapshot}: {receipt.row_count} synthetic rows")
        finally:
            with Session(migration) as tx, tx.begin():
                change_account(tx, "deactivate", operator, request_id=str(uuid4()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stop", action="store_true")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--check", action="store_true", help="Check the running demo.")
    parser.add_argument("--enable-ml", action="store_true", help="Serve the current research workspace with local model inference.")
    parser.add_argument("--model-python", type=Path, default=Path(sys.executable), help="Python executable with the model dependencies.")
    args = parser.parse_args()
    if args.check:
        from check_demo import main as check

        check()
        return

    cluster = demo_cluster()
    stop = cluster.runtime / "stop.request"
    pid = cluster.data / "postmaster.pid"
    if args.stop:
        if pid.exists():
            cluster.verify_live()
            stop.touch()
            for _ in range(50):
                if not pid.exists():
                    return
                time.sleep(0.25)
            # The terminal may have been closed before normal shutdown.
            with socket.socket() as sock:
                if sock.connect_ex((HOST, 8000)) == 0:
                    raise SystemExit("API still running. Use Ctrl+C in the START window.")
            cluster.stop()
        return

    if not args.prepare and not (DIST / "index.html").is_file():
        raise SystemExit("Missing frontend/dist-core. Run npm.cmd run build:core in frontend.")
    if args.enable_ml and not args.model_python.is_file():
        raise SystemExit("Model Python executable does not exist.")
    if not (cluster.bin / "pg_ctl.exe").is_file():
        raise SystemExit("PostgreSQL 18 binaries are required in Program Files or runtime/pgsql/bin.")
    with socket.socket() as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        try:
            sock.bind((HOST, 8000))
        except OSError:
            raise SystemExit("Port 8000 is busy. If already running, open " + URL)
    if not cluster.root.exists():
        print("Setting up your private demo database. Please wait...")
        cluster.initialize()
    cluster.start(recover_stale=True)
    try:
        stop.unlink(missing_ok=True)
        cluster.provision()
        cluster.migrate("dev")
        ensure_researcher(cluster)
        ensure_evidence(cluster)
        if args.prepare:
            return

        settings = load_settings(cluster.runtime / "runtime-dev.env")
        if (settings.db_system_identifier != cluster.local_identity() or settings.api_port != 8000
                or make_url(settings.database_url.get_secret_value()).database != DATABASES["dev"]):
            raise SystemExit("Unexpected demo database or API port")
        if args.enable_ml:
            model_python = str(args.model_python.resolve())
            settings = Settings.model_validate({
                **settings.model_dump(),
                "ml_enabled": True,
                "ml_python": model_python,
                "synthetic_model_python": model_python,
            })
        app = create_app(settings)
        app.mount("/", StaticFiles(directory=DIST, html=True), name="ui")
        server = uvicorn.Server(uvicorn.Config(
            app, host=HOST, port=8000, proxy_headers=False, access_log=False,
        ))
        print(f"\nResistMap   {URL}\nUsername    {USER}")
        print(f"Local password file   {cluster.runtime / 'demo-password.txt'}")
        print("Keep this window open. Use Ctrl+C or STOP.cmd to exit.\n")
        threading.Thread(target=watch, args=(server, stop, not args.no_browser), daemon=True).start()
        try:
            server.run()
        except KeyboardInterrupt:
            pass
    finally:
        if pid.exists():
            cluster.stop()


if __name__ == "__main__":
    main()
