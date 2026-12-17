"""Windows-native lifecycle for the dedicated synthetic PostgreSQL cluster."""
import argparse
import csv
import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import re
import secrets
import socket
import stat
import subprocess
import sys
from tempfile import NamedTemporaryFile
from time import monotonic, sleep

import psycopg
from psycopg import sql

from app.core.config import DATABASES, DB_PORT, HOST
from app.core.database import verify_target

ADMIN = "rm_cluster_admin"
ROLES = ("migration", "runtime", "import", "backup")
HBA = "host all all 127.0.0.1/32 scram-sha-256\n"
LEGACY_CONFIG = f"""listen_addresses = '{HOST}'
port = {DB_PORT}
password_encryption = 'scram-sha-256'
ssl = off
log_statement = 'none'
log_min_error_statement = 'panic'
log_parameter_max_length_on_error = 0
max_connections = 24
shared_buffers = '64MB'
"""
CONFIG = LEGACY_CONFIG + """log_min_messages = 'log'
log_error_verbosity = 'terse'
log_parameter_max_length = 0
"""
LOG_POLICY = {
    "log_min_messages": "log",
    "log_error_verbosity": "terse",
    "log_statement": "none",
    "log_min_error_statement": "panic",
    "log_parameter_max_length": "0",
    "log_parameter_max_length_on_error": "0",
}


class ClusterError(Exception):
    pass


class LoggingPolicyError(ClusterError):
    pass


def execute(argv, *, timeout=75):
    result = subprocess.run(
        [str(value) for value in argv], capture_output=True, text=True,
        errors="replace", timeout=timeout,
    )
    if result.returncode:
        raise ClusterError(f"{Path(argv[0]).name} failed with exit {result.returncode}")
    return result.stdout


def reject_reparse(path):
    for entry in (path, *path.parents):
        try:
            info = entry.lstat()
        except FileNotFoundError:
            continue
        if info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ClusterError("A dedicated path contains a reparse point")


def listeners():
    rows = []
    for line in execute([Path(os.environ["SystemRoot"]) / "System32/netstat.exe", "-ano"]).splitlines():
        fields = line.split()
        if (
            len(fields) == 5 and fields[0] == "TCP" and fields[3] == "LISTENING"
            and fields[1].endswith(f":{DB_PORT}")
        ):
            rows.append((fields[1], int(fields[4])))
    return rows


def process_image(pid):
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = (wintypes.HANDLE,)
    kernel.QueryFullProcessImageNameW.argtypes = (
        wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD),
    )
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        raise ClusterError("Could not verify the dedicated PostgreSQL process")
    try:
        size = wintypes.DWORD(32768)
        value = ctypes.create_unicode_buffer(size.value)
        if not kernel.QueryFullProcessImageNameW(handle, 0, value, ctypes.byref(size)):
            raise ClusterError("Could not verify the dedicated PostgreSQL executable")
        return Path(value.value).resolve()
    finally:
        kernel.CloseHandle(handle)


def current_user_sid():
    system32 = Path(os.environ["SystemRoot"]) / "System32"
    identity = execute([system32 / "whoami.exe", "/user", "/fo", "csv", "/nh"])
    sid = next(csv.reader(line for line in identity.splitlines() if line.strip()))[1]
    if not re.fullmatch(r"S-1-(?:[0-9]+-)*[0-9]+", sid):
        raise ClusterError("Could not identify the current Windows account")
    return sid


class Cluster:
    def __init__(self):
        self.root = Path(os.environ["LOCALAPPDATA"]) / "ResistMap" / "postgresql18"
        self.data = self.root / "data"
        self.runtime = self.root / "runtime"
        self.manifest = self.runtime / "cluster.json"
        self.keys = self.runtime / "credentials.json"
        self.bin = Path(os.environ["ProgramFiles"]) / "PostgreSQL/18/bin"
        self.sid = current_user_sid()
        for target in (
            self.data, self.manifest, self.keys, self.root / "logs/postgres.log",
            self.data / "postgresql.conf", self.data / "postgresql.auto.conf",
            self.data / "pg_hba.conf", self.data / "postmaster.pid",
            *(self.runtime / f"runtime-{profile}.env" for profile in DATABASES),
        ):
            reject_reparse(target)
        repository = Path(__file__).resolve().parents[3]
        if self.root.resolve().is_relative_to(repository) or self.root.resolve().is_relative_to(self.bin.parent):
            raise ClusterError("Cluster path conflicts with the checkout or installation")

    def native(self, name, *args):
        exe = self.bin / f"{name}.exe"
        reject_reparse(exe)
        return execute([exe, *args], timeout=900 if name == "initdb" else 75)

    def disk_identifier(self):
        report = self.native("pg_controldata", "-D", self.data)
        match = re.search(r"^Database system identifier:\s+([0-9]+)$", report, re.MULTILINE)
        if not match:
            raise ClusterError("Could not read PostgreSQL control identity")
        return match[1]

    def local_identity(self, *, expected_config=CONFIG):
        manifest = json.loads(self.manifest.read_text())
        if (
            manifest["system_identifier"] != self.disk_identifier()
            or manifest["owner_sid"] != self.sid
            or Path(manifest["data"]).resolve() != self.data.resolve()
            or manifest["port"] != DB_PORT
            or (self.data / "postgresql.conf").read_text() != expected_config
            or (self.data / "pg_hba.conf").read_text() != HBA
            or any(
                line.strip() and not line.lstrip().startswith("#")
                for line in (self.data / "postgresql.auto.conf").read_text().splitlines()
            )
        ):
            raise ClusterError("Dedicated cluster files or identity do not match")
        return manifest["system_identifier"]

    def initialize(self):
        for executable in ("postgres", "initdb", "pg_ctl", "pg_controldata"):
            if not re.search(r"\b18\.\d+\b", self.native(executable, "--version")):
                raise ClusterError("A supported PostgreSQL 18 executable is required")
        self.check_free_port()
        if self.root.exists():
            raise ClusterError("The dedicated directory already exists; initialization cannot replace it")
        self.root.mkdir(parents=True)
        icacls = Path(os.environ["SystemRoot"]) / "System32/icacls.exe"
        execute([icacls, self.root, "/inheritance:r", "/grant:r", f"*{self.sid}:(OI)(CI)F", "*S-1-5-18:(OI)(CI)F"])
        self.runtime.mkdir()
        (self.root / "logs").mkdir()
        passwords = {ADMIN: secrets.token_hex(32)}
        for profile in DATABASES:
            passwords.update({f"rm_{profile}_{role}": secrets.token_hex(32) for role in ROLES})
        csrf = {profile: secrets.token_hex(32) for profile in DATABASES}
        self.keys.write_text(json.dumps({"passwords": passwords, "csrf": csrf}), encoding="ascii")
        password_file = self.runtime / "initdb-password"
        password_file.write_text(passwords[ADMIN] + "\n", encoding="ascii")
        try:
            self.native(
                "initdb", "-D", self.data, "-U", ADMIN, "--encoding=UTF8",
                "--locale=C", "--auth=scram-sha-256", f"--pwfile={password_file}",
            )
        finally:
            password_file.unlink()
        (self.data / "postgresql.conf").write_text(CONFIG, encoding="ascii")
        (self.data / "pg_hba.conf").write_text(HBA, encoding="ascii")
        self.manifest.write_text(json.dumps({
            "system_identifier": self.disk_identifier(), "data": str(self.data),
            "owner_sid": self.sid, "port": DB_PORT,
        }), encoding="ascii")
        print("Initialized dedicated SCRAM cluster in a restricted local directory")

    @staticmethod
    def check_free_port():
        if listeners():
            raise ClusterError("The dedicated port is occupied")
        with socket.socket() as check:
            check.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            check.bind((HOST, DB_PORT))

    def connect(self, database, role, *, autocommit=False):
        keys = json.loads(self.keys.read_text())["passwords"]
        return psycopg.connect(
            host=HOST, port=DB_PORT, dbname=database, user=role, password=keys[role],
            connect_timeout=3, sslmode="disable", autocommit=autocommit,
            options="-c statement_timeout=10000 -c lock_timeout=2000 -c search_path=pg_catalog",
        )

    def verify_live(self, *, announce=True):
        return self._verify_live(expected_config=CONFIG, require_logging=True, announce=announce)

    def _verify_live(self, *, expected_config, require_logging, announce=True):
        system_identifier = self.local_identity(expected_config=expected_config)
        state = (self.data / "postmaster.pid").read_text().splitlines()
        pid = int(state[0])
        if (
            Path(state[1]).resolve() != self.data.resolve() or int(state[3]) != DB_PORT
            or listeners() != [(f"{HOST}:{DB_PORT}", pid)]
            or process_image(pid) != (self.bin / "postgres.exe").resolve()
        ):
            raise ClusterError("Listener does not belong exclusively to the dedicated loopback process")
        with self.connect("postgres", ADMIN) as connection:
            verify_target(connection, database="postgres", role=ADMIN, system_identifier=system_identifier)
            directory, address, auth, version, config_path, hba_path = connection.execute(
                "SELECT current_setting('data_directory'), current_setting('listen_addresses'), "
                "current_setting('password_encryption'), current_setting('server_version'), "
                "current_setting('config_file'), current_setting('hba_file')"
            ).fetchone()
            rules = connection.execute(
                "SELECT type, address, netmask, auth_method, error FROM pg_catalog.pg_hba_file_rules"
            ).fetchall()
            if (
                Path(directory).resolve() != self.data.resolve()
                or Path(config_path).resolve() != self.data / "postgresql.conf"
                or Path(hba_path).resolve() != self.data / "pg_hba.conf"
                or address != HOST or auth != "scram-sha-256"
                or not version.startswith("18.")
                or rules != [("host", HOST, "255.255.255.255", "scram-sha-256", None)]
            ):
                raise ClusterError("Live server isolation is incompatible")
            if require_logging:
                effective = dict(connection.execute(
                    "SELECT name, setting FROM pg_catalog.pg_settings WHERE name = ANY(%s)",
                    (list(LOG_POLICY),),
                ).fetchall())
                if effective != LOG_POLICY:
                    raise LoggingPolicyError("The dedicated server log policy is not effective")
        if announce:
            print(f"Verified PostgreSQL {version} at {HOST}:{DB_PORT}, dedicated PID {pid}, SCRAM")
        return system_identifier

    def harden_logging(self):
        path = self.data / "postgresql.conf"
        previous = path.read_text()
        if previous not in {CONFIG, LEGACY_CONFIG}:
            raise ClusterError("Unrecognized cluster configuration; no change made")
        identity = self._verify_live(expected_config=previous, require_logging=False)
        if previous == LEGACY_CONFIG:
            # Publish a complete config atomically within the restricted directory.
            with NamedTemporaryFile(mode="w", encoding="ascii", dir=self.data, delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(CONFIG)
            try:
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)
        self.native("pg_ctl", "-D", self.data, "reload")
        deadline = monotonic() + 10
        while True:
            try:
                if self.verify_live() != identity:
                    raise ClusterError("Dedicated cluster identity changed during reload")
                print("Verified dedicated PostgreSQL server log policy after reload")
                return
            except LoggingPolicyError:
                if monotonic() >= deadline:
                    raise
                sleep(0.25)

    def start(self, *, recover_stale=False):
        self.local_identity()
        control = self.bin / "pg_ctl.exe"
        reject_reparse(control)
        if (self.data / "postmaster.pid").exists():
            if not recover_stale or listeners():
                self.verify_live()
                return
            status = subprocess.run(
                [control, "-D", self.data, "status"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10,
            )
            # Let PostgreSQL handle its stale lock after confirming no server is running.
            if status.returncode != 3:
                self.verify_live()
                return
        self.check_free_port()
        # A started Windows child may retain the parent's output handles. The
        # dedicated log receives PostgreSQL output; do not capture it in a pipe.
        result = subprocess.run(
            [control, "-D", self.data, "-l", self.root / "logs/postgres.log", "-w", "-t", "30", "start"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40,
        )
        if result.returncode:
            raise ClusterError(f"pg_ctl start failed with exit {result.returncode}")
        self.verify_live()

    def stop(self):
        self.verify_live()
        self.native("pg_ctl", "-D", self.data, "-m", "fast", "-w", "-t", 30, "stop")
        if listeners():
            raise ClusterError("A listener remains on the dedicated port")
        print("Stopped only the verified ResistMap cluster")

    def provision(self):
        identifier = self.verify_live()
        keys = json.loads(self.keys.read_text())
        with self.connect("postgres", ADMIN, autocommit=True) as connection:
            connection.execute("REVOKE ALL ON DATABASE postgres, template0, template1 FROM PUBLIC")
            for profile, database in DATABASES.items():
                names = [f"rm_{profile}_{role}" for role in ROLES]
                for role in names:
                    existing = connection.execute(
                        "SELECT rolcanlogin, rolsuper, rolcreatedb, rolcreaterole, "
                        "rolinherit, rolreplication, rolbypassrls, "
                        "EXISTS (SELECT 1 FROM pg_auth_members WHERE member = pg_roles.oid) "
                        "FROM pg_roles WHERE rolname = %s", (role,),
                    ).fetchone()
                    if existing is None:
                        verifier = connection.pgconn.encrypt_password(
                            keys["passwords"][role].encode(), role.encode(), b"scram-sha-256"
                        ).decode()
                        connection.execute(sql.SQL(
                            "CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE "
                            "NOINHERIT NOREPLICATION NOBYPASSRLS PASSWORD {}"
                        ).format(sql.Identifier(role), sql.Literal(verifier)))
                    elif existing != (True, False, False, False, False, False, False, False):
                        raise ClusterError("Unexpected attributes or memberships on a provisioned role")
                owner = connection.execute(
                    "SELECT pg_get_userbyid(datdba) FROM pg_database WHERE datname = %s",
                    (database,),
                ).fetchone()
                if owner is None:
                    connection.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(
                        sql.Identifier(database), sql.Identifier(names[0]),
                    ))
                elif owner != (names[0],):
                    raise ClusterError("Existing dedicated database has unexpected owner")
                database_id = sql.Identifier(database)
                connection.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(database_id))
                connection.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(
                    database_id, sql.SQL(", ").join(map(sql.Identifier, names)),
                ))
                with self.connect(database, ADMIN) as db:
                    verify_target(db, database=database, role=ADMIN, system_identifier=identifier)
                    db.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
                    db.execute(sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(
                        sql.SQL(", ").join(map(sql.Identifier, names[1:])),
                    ))
                    db.execute("REVOKE ALL ON FUNCTION pg_catalog.pg_control_system() FROM PUBLIC")
                    db.execute(sql.SQL("GRANT EXECUTE ON FUNCTION pg_catalog.pg_control_system() TO {}").format(
                        sql.SQL(", ").join(map(sql.Identifier, (ADMIN, *names))),
                    ))
                for name in names:
                    with self.connect(database, name) as restricted:
                        verify_target(restricted, database=database, role=name, system_identifier=identifier)
                (self.runtime / f"runtime-{profile}.env").write_text(
                    f"DATABASE_URL=postgresql+psycopg://{names[1]}:{keys['passwords'][names[1]]}"
                    f"@{HOST}:{DB_PORT}/{database}\nDB_SYSTEM_IDENTIFIER={identifier}\n"
                    f"CSRF_HMAC_KEY={keys['csrf'][profile]}\n"
                    'ALLOWED_ORIGINS=["http://127.0.0.1:8000","http://127.0.0.1:5173"]\n', encoding="ascii",
                )
        print("Verified separate development and disposable test identities")

    def migrate(self, profile):
        from alembic import command
        from alembic.config import Config
        from sqlalchemy import create_engine
        from sqlalchemy.pool import NullPool

        identity = self.verify_live()
        database, role = DATABASES[profile], f"rm_{profile}_migration"

        def connect():
            connection = self.connect(database, role)
            try:
                verify_target(connection, database=database, role=role, system_identifier=identity)
                connection.rollback()
                return connection
            except BaseException:
                connection.close()
                raise

        engine = create_engine("postgresql+psycopg://", creator=connect, poolclass=NullPool, hide_parameters=True)
        try:
            with engine.begin() as connection:
                settings = Config(str(Path(__file__).resolve().parents[2] / "alembic.ini"))
                settings.attributes.update(connection=connection, profile=profile)
                command.upgrade(settings, "head")
        finally:
            engine.dispose()
        print(f"Applied or confirmed the current migration chain for {database}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("init", "start", "verify", "provision", "migrate", "stop", "harden-logging"))
    parser.add_argument("--profile", choices=tuple(DATABASES), default="dev")
    args = parser.parse_args()
    try:
        cluster = Cluster()
        action = {
            "init": cluster.initialize, "start": cluster.start, "verify": cluster.verify_live,
            "provision": cluster.provision, "migrate": lambda: cluster.migrate(args.profile),
            "stop": cluster.stop, "harden-logging": cluster.harden_logging,
        }
        action[args.action]()
    except ClusterError as error:
        sys.exit(str(error))
    except Exception as error:
        sys.exit(f"Dedicated cluster operation failed safely ({type(error).__name__})")


if __name__ == "__main__":
    main()
