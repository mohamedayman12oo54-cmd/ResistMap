"""Create and inventory a restricted pre-migration backup of the dedicated development DB."""
import argparse
from datetime import UTC, datetime
from hashlib import file_digest
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import mkdtemp

from app.cli.cluster import Cluster, reject_reparse
from app.core.database import DB_PORT, HOST, verify_target

DATABASE = "resistmap_dev"
ROLE = "rm_dev_backup"
BACKUP_PREFIX = {
    "0001_foundation": "wp03-pre-", "0002_evidence": "wp05-pre-",
    "0003_research": "wp06-pre-", "0004_identity": "wp07-pre-",
    "0005_case_lifecycle": "wp08-pre-",
    "0006_reviews": "wp09-pre-",
    "0007_disputes": "wp10-pre-",
    "0008_output": "wp12-pre-",
    "0009_case_actions": "wp14-pre-",
}


def backup(cluster, candidate, expected_revision="0001_foundation"):
    identity = cluster.verify_live()
    with cluster.connect(DATABASE, ROLE) as connection:
        verify_target(connection, database=DATABASE, role=ROLE, system_identifier=identity)
        revision = connection.execute("SELECT version_num FROM public.alembic_version").fetchall()
        if revision != [(expected_revision,)]:
            raise ValueError("Expected predecessor revision")
    parent = cluster.root / "backups"
    reject_reparse(parent)
    parent.mkdir(exist_ok=True)
    folder = Path(mkdtemp(prefix=BACKUP_PREFIX[expected_revision], dir=parent))
    target = folder / "resistmap-dev.dump"
    pgpass = folder / "pgpass"
    password = json.loads(cluster.keys.read_text(encoding="ascii"))["passwords"][ROLE]
    if not re.fullmatch(r"[0-9a-f]{64}", password):
        raise ValueError("Unexpected local credential")
    pgpass.write_text(f"{HOST}:{DB_PORT}:{DATABASE}:{ROLE}:{password}\n", encoding="ascii")
    env = {key: os.environ[key] for key in ("SystemRoot", "WINDIR") if key in os.environ}
    env.update(PGPASSFILE=str(pgpass), PGCONNECT_TIMEOUT="3", PGSSLMODE="disable",
               PGOPTIONS="-c statement_timeout=60000 -c lock_timeout=2000")
    binary = cluster.bin / "pg_dump.exe"
    reject_reparse(binary)
    try:
        result = subprocess.run(
            [str(binary), "--host", HOST, "--port", str(DB_PORT), "--username", ROLE,
             "--dbname", DATABASE, "--no-password", "--format", "custom", "--file", str(target)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=75, env=env,
        )
    finally:
        pgpass.unlink(missing_ok=True)
    if result.returncode:
        raise RuntimeError("Guarded pg_dump failed")
    with target.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    if not cluster.native("pg_restore", "--list", target):
        raise RuntimeError("Backup archive could not be listed")
    evidence = {
        "archive_folder": folder.name, "archive_name": target.name, "sha256": digest,
        "revision": revision[0][0], "candidate": candidate,
        "created_at_utc": datetime.now(UTC).isoformat(), "archive_listing": "verified",
    }
    (folder / "evidence.json").write_text(json.dumps(evidence, indent=2), encoding="ascii")
    return evidence


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--revision", choices=tuple(BACKUP_PREFIX), default="0001_foundation")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.candidate):
        sys.exit("Invalid candidate SHA")
    try:
        print(json.dumps(backup(Cluster(), args.candidate, args.revision)))
    except Exception:
        sys.exit("Guarded pre-migration backup failed")


if __name__ == "__main__":
    main()
