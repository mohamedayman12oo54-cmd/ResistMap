"""Versioned canonical byte representation for the internal manifest only."""
from hashlib import sha256
from hmac import compare_digest
import json

from pydantic import ValidationError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.output.schemas import SCHEMA_VERSION, SNAPSHOT_BYTES, References, Snapshot


def invalid_snapshot():
    return ApiProblem(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure")


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(snapshot):
    payload = encoded(snapshot.model_dump(mode="json"))
    if len(payload) > SNAPSHOT_BYTES:
        raise ValueError("Manifest byte budget exceeded")
    return sha256(payload).hexdigest()


def reference_metadata(schema_version, value):
    if schema_version != SCHEMA_VERSION:
        raise invalid_snapshot()
    try:
        return References.model_validate_json(encoded(value))
    except (ValidationError, TypeError, ValueError):
        raise invalid_snapshot() from None


def checked_snapshot(row):
    if row["schema_version"] != SCHEMA_VERSION:
        raise invalid_snapshot()
    try:
        snapshot = Snapshot.model_validate_json(encoded(row["snapshot"]))
        if compare_digest(digest(snapshot), row["snapshot_sha256"]):
            return snapshot
    except (ValidationError, TypeError, ValueError):
        pass
    raise invalid_snapshot()
