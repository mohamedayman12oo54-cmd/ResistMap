"""Generate or check the deterministic WP-14 inventory against the dedicated test profile."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json

from app.cli.cluster import Cluster
from app.core.config import load_settings
from app.core.database import REVISION, verify_target
from app.main import create_app
from tests.contract.test_baseline import (
    BACKEND, REFERENCE, test_canonical_blob_semantically_valid, verify_generated_contract,
)

BASE = "f0095b9cb4a66f9bf7a21c6ca40e3db9ef1bb5b4"
ROOT = BACKEND.parent
ARCH = (ROOT / REFERENCE).parent
TARGET = ROOT / "docs/evidence/p0_coverage.json"
CONTRACT_TEST = "backend/tests/contract/test_baseline.py"


def database_inventory(cluster, identity):
    with (ARCH / "BE-03_Physical_Schema_Dictionary.csv").open(encoding="utf-8-sig", newline="") as stream:
        expected = {(r["table"], r["column"]) for r in csv.DictReader(stream) if r["phase"] == "P0"}
    with cluster.connect("resistmap_test", "rm_test_migration") as db:
        db.execute("SET TRANSACTION READ ONLY")
        verify_target(db, database="resistmap_test", role="rm_test_migration", system_identifier=identity)
        actual = set(db.execute(
            "SELECT c.table_name,c.column_name FROM information_schema.columns c "
            "JOIN information_schema.tables t USING (table_catalog,table_schema,table_name) "
            "WHERE c.table_schema='public' AND t.table_type='BASE TABLE' AND c.table_name<>'alembic_version'"
        ))
        assert db.execute("SELECT version_num FROM public.alembic_version").fetchall() == [(REVISION,)]
    assert actual == expected
    tables = Counter(table for table, column in actual)
    return {
        "domain_table_count": len(tables), "domain_column_count": len(actual), "columns_per_table": dict(tables),
        "revision": REVISION, "migrations": sorted(p.stem for p in (BACKEND / "alembic/versions").glob("*.py")),
        "dictionary": "docs/resistmap/04_backend_architecture/BE-03_Physical_Schema_Dictionary.csv",
        "evidence": "backend/tests/integration/test_evidence_schema.py",
    }


def routes(document, prefix):
    return [
        (op["operationId"], method.upper(), prefix + path, op["tags"][0], op["x-release-gate"])
        for path, methods in document["paths"].items() for method, op in methods.items()
    ]


def inventory():
    cluster = Cluster()
    identity = cluster.verify_live()
    test_canonical_blob_semantically_valid()
    # The contract test above verifies these bytes against the canonical Git blob.
    # Windows may convert the documentation checkout to CRLF.
    payload = (BACKEND / "contracts/BE-06_OpenAPI_Baseline.json").read_bytes()
    assert (ROOT / REFERENCE).read_bytes().replace(b"\r\n", b"\n") == payload
    canonical = json.loads(payload)
    generated = create_app(load_settings(cluster.runtime / "runtime-test.env")).openapi()
    verify_generated_contract(generated)
    prefix = canonical["servers"][0]["url"]
    expected = routes(canonical, prefix)
    actual = routes(generated, "")
    with (ARCH / "BE-04_Endpoint_Register.csv").open(encoding="utf-8-sig", newline="") as stream:
        register = [(r["operation_id"], r["method"], prefix + r["path_relative_to_api_v1"],
                     r["module"], r["release_gate"]) for r in csv.DictReader(stream)]
    assert sorted(register) == sorted(expected)
    ids = Counter(row[0] for row in actual)
    duplicates = sorted(key for key, count in ids.items() if count > 1)
    assert not duplicates and sorted(expected) == sorted(actual)
    operations = [
        dict(operation_id=key, method=method, canonical_path=path, module=module, release_classification=gate,
             implemented=gate == "P0", implementation_status="IMPLEMENTED" if gate == "P0" else "CONDITIONAL_DISABLED",
             contract_verification="PASS", evidence=CONTRACT_TEST)
        for key, method, path, module, gate in sorted(expected)
    ]
    return {
        "artifact_schema_version": "1.0", "project": "ResistMap", "accepted_base_sha": BASE,
        "canonical_contract_version": canonical["info"]["version"], "source_contract": REFERENCE,
        "canonical_contract_sha256": sha256(payload).hexdigest(),
        "expected_p0_count": sum(row[-1] == "P0" for row in expected),
        "implemented_p0_count": sum(row[-1] == "P0" for row in actual),
        "missing_p0_operation_ids": sorted(row[0] for row in expected if row[-1] == "P0" and row not in actual),
        "unexpected_operation_ids": sorted(row[0] for row in actual if row not in expected),
        "duplicate_operation_ids": duplicates,
        "p0_operations": [op for op in operations if op["implemented"]],
        "conditional_p1_operations": [op for op in operations if not op["implemented"]],
        "core_database": database_inventory(cluster, identity),
        "functional_implementation": "COMPLETE_LOCAL_SYNTHETIC", "formal_release_status": "NOT_APPROVED",
        "gates": {"RG-03": "NOT_FULLY_CLEARED", "RG-04": "PENDING_COORDINATOR_REVIEW", "RG-05": "NOT_CLEARED"},
        "evidence": "docs/evidence/WP-14-verification.md",
        "outstanding_obligations": [
            "D-001 WP-10 F-WP10-001 OPEN_DEFERRED_TO_WP15",
            "D-002 WP-11 formal S2/M3 and RG-03 acceptance",
            "D-003 WP-12 remaining specialized assessment",
            "D-004 WP-13 specialized and consolidated verification",
            "WP-14 T-14.02 independent review and specialized scenario portions",
            "WP-15 full backup restore, reproducibility and consolidated acceptance",
        ],
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = inventory()
    content = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.check:
        assert TARGET.read_text(encoding="utf-8") == content
    else:
        TARGET.write_text(content, encoding="utf-8", newline="\n")
    print("Verified P0", result["implemented_p0_count"], "conditional P1", len(result["conditional_p1_operations"]),
          "tables", result["core_database"]["domain_table_count"], "columns", result["core_database"]["domain_column_count"])
