"""Read the pinned synthetic fixture catalog and bounded, approved bytes."""
import ctypes
from ctypes import wintypes
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import sys

ROOT = Path(__file__).absolute().parents[3] / "tests/fixtures/synthetic"
MANIFEST_SHA256 = "90958e59d6e8ff06b7933ce1b255f066bfcaa16d98950a06e564360e5c8edd4a"
PURPOSE = "engineering_demo"
AUDIENCE = "internal_engineering"
OPERATIONS = frozenset({"import", "view", "analyze"})
KINDS = frozenset({"genome_metadata", "ast", "crosswalk"})
MAX_BYTES = 65536


class EvidenceError(Exception):
    """An approved diagnostic code; no file, row, or database details."""

    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class Fixture:
    key: str
    namespace: str
    provider: str
    snapshot: str
    kind: str
    basename: str
    digest: str
    header: tuple[str, ...]
    identifiers: dict[str, str]
    projection: dict[str, str]
    expected: dict[str, int]
    parser: str
    rule: str
    authority: str
    basis: str
    limits: dict[str, int]


def _verify_opened_file(stream, path: Path) -> None:
    opened = os.fstat(stream.fileno())
    if not stat.S_ISREG(opened.st_mode) or not os.path.samestat(opened, path.lstat()):
        raise EvidenceError("ARTIFACT_INVALID")
    if sys.platform == "win32":
        from msvcrt import get_osfhandle

        api = ctypes.WinDLL("kernel32", use_last_error=True).GetFinalPathNameByHandleW
        api.argtypes = (wintypes.HANDLE, wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD)
        api.restype = wintypes.DWORD
        result = ctypes.create_unicode_buffer(32768)
        length = api(get_osfhandle(stream.fileno()), result, len(result), 0)
        if not 0 < length < len(result) or Path(result.value.removeprefix("\\\\?\\")) != path:
            raise EvidenceError("ARTIFACT_INVALID")
    elif path.resolve(strict=True) != path:
        raise EvidenceError("ARTIFACT_INVALID")


def bounded_bytes(basename: str, limit: int) -> bytes:
    if not basename or Path(basename).name != basename or ":" in basename or "/" in basename or "\\" in basename:
        raise EvidenceError("ARTIFACT_INVALID")
    path = ROOT / basename
    try:
        for entry in (path, *path.parents):
            metadata = entry.lstat()
            if (
                stat.S_ISLNK(metadata.st_mode)
                or getattr(metadata, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            ):
                raise EvidenceError("ARTIFACT_INVALID")
        if not stat.S_ISREG(path.lstat().st_mode):
            raise EvidenceError("ARTIFACT_INVALID")
        with path.open("rb") as stream:
            _verify_opened_file(stream, path)
            payload = stream.read(limit + 1)
    except OSError:
        raise EvidenceError("ARTIFACT_INVALID") from None
    if not payload or len(payload) > limit:
        raise EvidenceError("ARTIFACT_INVALID")
    return payload


@lru_cache(maxsize=1)
def catalog() -> tuple[Fixture, ...]:
    payload = bounded_bytes("manifest.json", MAX_BYTES)
    if sha256(payload).hexdigest() != MANIFEST_SHA256:
        raise EvidenceError("MANIFEST_DENIED")
    document = json.loads(payload)
    if (
        document["synthetic"] is not True or document["origin"] != "project_authored"
        or document["purpose"] != PURPOSE or document["audience"] != AUDIENCE
        or set(document["operations"]) != OPERATIONS
        or (document["encoding"], document["delimiter"], document["null_token"]) != ("utf-8-no-bom", ",", r"\N")
    ):
        raise EvidenceError("MANIFEST_DENIED")
    fixtures = []
    for key, entry in document["permitted"].items():
        if entry["record_kind"] not in KINDS:
            raise EvidenceError("MANIFEST_DENIED")
        fixtures.append(Fixture(
            key, document["namespace"], document["provider"], entry["snapshot"], entry["record_kind"],
            entry["file"], entry["sha256"], tuple(entry["header"]), entry["identifiers"], entry["projection"],
            entry["expected"], document["parser_version"], document["rule_version"], document["authority"],
            document["basis"], document["limits"],
        ))
    return tuple(fixtures)


def approved_fixture(key: str) -> Fixture:
    for fixture in catalog():
        if fixture.key == key:
            return fixture
    raise EvidenceError("MANIFEST_DENIED")


def read_artifact(fixture: Fixture) -> bytes:
    payload = bounded_bytes(fixture.basename, min(MAX_BYTES, fixture.limits["file_bytes"]))
    if sha256(payload).hexdigest() != fixture.digest:
        raise EvidenceError("SNAPSHOT_CONFLICT")
    return payload
