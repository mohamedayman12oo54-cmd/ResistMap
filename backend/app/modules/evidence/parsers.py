"""Lossless fixture parsing and lexical measurements without interpretation."""
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from io import StringIO
import json
import re

from app.modules.evidence.fixtures import EvidenceError, Fixture

COMPARATOR = r"<=|>=|<|>|="
NUMBER = r"[0-9]{1,12}(?:\.[0-9]{1,12})?"
SCALAR = re.compile(rf"(?P<sign>{COMPARATOR})?(?P<number>{NUMBER})")
COMPOUND = re.compile(rf"(?P<sign>{COMPARATOR})?{NUMBER}/{NUMBER}")
SIGNS = frozenset({"<=", ">=", "<", ">", "="})
MISSING = frozenset({None, "", "NA"})


@dataclass(frozen=True)
class Measurement:
    status: str
    comparator: str | None = None
    value: Decimal | None = None
    sign_conflict: bool = False


def parse_measurement(raw: str | None, separate_sign: str | None) -> Measurement:
    separate = None if separate_sign in MISSING else separate_sign
    if raw in MISSING:
        return Measurement("missing")
    match = SCALAR.fullmatch(raw)
    compound = COMPOUND.fullmatch(raw)
    lexical = match or compound
    if separate is not None and separate not in SIGNS:
        return Measurement("ambiguous", sign_conflict=True)
    if lexical:
        sign = lexical["sign"]
        if sign and separate and sign != separate:
            return Measurement("ambiguous", sign_conflict=True)
        if compound:
            return Measurement("compound")
        comparator = sign or separate or "="
        return Measurement("scalar" if comparator == "=" else "censored", comparator, Decimal(match["number"]))
    return Measurement("ambiguous" if raw.startswith(("==", "><", "<>")) else "unparsed")


@dataclass(frozen=True)
class ParsedRecord:
    raw: dict[str, str | None]
    digest: str
    claims: list[tuple[str, str, str]]
    projection: dict
    flags: tuple[str, ...]


def null_decode(cell: str) -> str | None:
    if cell == r"\N":
        return None
    # A doubled leading backslash escapes a literal leading backslash.
    return cell[1:] if cell.startswith("\\\\") else cell


def parse_artifact(payload: bytes, fixture: Fixture) -> list[ParsedRecord]:
    limits = fixture.limits
    if not payload or len(payload) > limits["file_bytes"] or payload.startswith(b"\xef\xbb\xbf"):
        raise EvidenceError("ARTIFACT_INVALID")
    parsed = []
    try:
        decoded = payload.decode("utf-8", errors="strict")
        if "\x00" in decoded:
            raise EvidenceError("ARTIFACT_INVALID")
        reader = csv.reader(StringIO(decoded, newline=""), delimiter=",", strict=True)
        header = tuple(next(reader, ()))
        if (
            header != fixture.header or len(set(header)) != len(header) or len(header) > limits["columns"]
            or set(fixture.identifiers) | set(fixture.projection) != set(header)
        ):
            raise EvidenceError("ARTIFACT_INVALID")
        for ordinal, values in enumerate(reader, 1):
            if (
                ordinal > limits["rows"] or len(values) != len(header)
                or any(len(cell) > limits["field_characters"] for cell in values)
            ):
                raise EvidenceError("ARTIFACT_INVALID")
            raw = dict(zip(header, map(null_decode, values), strict=True))
            canonical = json.dumps(list(raw.items()), ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            digest = sha256(canonical).hexdigest()
            claims = [(field, ns, raw[field]) for field, ns in fixture.identifiers.items() if raw[field] not in MISSING]
            projection = {target: raw[field] for field, target in fixture.projection.items()}
            flags = []
            if any(cell in MISSING for cell in raw.values()):
                flags.append("missing_reported_value")
            if fixture.kind == "ast":
                measurement = parse_measurement(projection["measurement_raw"], projection["sign_raw"])
                projection.update(
                    parse_status=measurement.status, parsed_comparator=measurement.comparator, parsed_value=measurement.value,
                )
                if measurement.status in {"compound", "ambiguous", "unparsed"}:
                    flags.append("measurement_uncertain")
                if measurement.sign_conflict:
                    flags.append("measurement_sign_conflict")
                label = projection["antibiotic_raw"]
                if label not in MISSING and label not in {"synthetic-agent-a", "synthetic-agent-b"}:
                    flags.append("unsupported_label")
            parsed.append((raw, digest, claims, projection, flags))
    except (UnicodeError, csv.Error):
        raise EvidenceError("ARTIFACT_INVALID") from None
    if not parsed:
        raise EvidenceError("ARTIFACT_INVALID")
    duplicates = Counter(row[1] for row in parsed)
    identifiers = defaultdict(set)
    for _, digest, claims, _, _ in parsed:
        for _, namespace, value in claims:
            identifiers[namespace, value].add(digest)
    result = []
    for raw, digest, claims, projection, flags in parsed:
        if duplicates[digest] > 1:
            flags.append("duplicate_occurrence")
        if any(len(identifiers[namespace, value]) > 1 for _, namespace, value in claims):
            flags.append("colliding_identifier")
        result.append(ParsedRecord(raw, digest, claims, projection, tuple(flags)))
    return result
