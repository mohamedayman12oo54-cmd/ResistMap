"""WP-15. Capture the application contract only after the predecessor verifier succeeds."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from app.cli.cluster import Cluster
from app.core.config import load_settings
from app.main import create_app
from tests.contract.test_baseline import verify_generated_contract
from tools.p0_coverage import inventory, TARGET


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def main():
    if not __debug__:
        raise RuntimeError("Verification requires assertions")
    facts = inventory()
    assert facts == json.loads(TARGET.read_text("utf-8"))
    blobs = git("ls-files", "-s", "--", "contracts/*Baseline.json", "../docs/resistmap/*/*Baseline.json")
    ids = [row.split()[1] for row in blobs.splitlines()]
    assert len(ids) == 3 and len(set(ids)) == 1
    generated = create_app(load_settings(Cluster().runtime / "runtime-test.env")).openapi()
    verify_generated_contract(generated)
    payload = json.dumps(generated, sort_keys=True, separators=(",", ":")).encode()
    local = Path(".local") / git("rev-parse", "HEAD")
    local.mkdir(parents=True, exist_ok=True)
    (local / "generated.json").write_bytes(payload)
    result = dict(
        tested_commit=local.name, backend_tree=git("rev-parse", "HEAD:backend"),
        canonical_blob=ids[0], generated_sha256=sha256(payload).hexdigest(),
        generated_encoding="Python json.dumps sorted keys, compact separators, ASCII, no newline",
        validator="openapi-spec-validator 0.9.0", canonical_semantics="PASS", generated_semantics="PASS",
        comparison="PASS", schema_discrepancies=[], response_discrepancies=[],
        assertions="Methods, paths, IDs, parameters, normalized DTOs including required/nullability, "
                   "responses, status codes, headers, security schemes, access metadata and release gates",
        limitations="Producer only. Resolve references, normalize required order and const, omit schema titles, "
                    "descriptions and password format. Does not establish wire behavior or release acceptance.",
        **{key: value for key, value in facts.items() if key in {
            "canonical_contract_version", "canonical_contract_sha256", "expected_p0_count",
            "implemented_p0_count", "missing_p0_operation_ids", "unexpected_operation_ids",
            "duplicate_operation_ids", "p0_operations", "conditional_p1_operations", "core_database",
        }},
    )
    (TARGET.parent / "contract_diff.json").write_text(json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(local.name, result["generated_sha256"])


if __name__ == "__main__":
    main()
