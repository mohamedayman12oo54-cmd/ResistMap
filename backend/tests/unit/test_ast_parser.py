from decimal import Decimal

import pytest

from app.modules.evidence.fixtures import EvidenceError, approved_fixture, bounded_bytes
from app.modules.evidence.parsers import null_decode, parse_artifact, parse_measurement


@pytest.mark.parametrize(("raw", "sign", "status", "comparator", "numeric", "conflict"), [
    ("4", "", "scalar", "=", "4", False),
    (">16", None, "censored", ">", "16", False),
    ("<0.25", "<", "censored", "<", "0.25", False),
    ("4", ">=", "censored", ">=", "4", False),
    ("<=8/4", None, "compound", None, None, False),
    ("8/4", "", "compound", None, None, False),
    ("==6", "", "ambiguous", None, None, False),
    ("", "", "missing", None, None, False),
    (None, "", "missing", None, None, False),
    ("NA", "", "missing", None, None, False),
    (">8", "<", "ambiguous", None, None, True),
    ("4", "maybe", "ambiguous", None, None, True),
    ("4e9", "", "unparsed", None, None, False),
    ("NaN", "", "unparsed", None, None, False),
    ("Infinity", "", "unparsed", None, None, False),
    ("1234567890123", "", "unparsed", None, None, False),
    (" 4 ", "", "unparsed", None, None, False),
])
def test_lexical_measurement(raw, sign, status, comparator, numeric, conflict):
    parsed = parse_measurement(raw, sign)
    assert (parsed.status, parsed.comparator, parsed.value, parsed.sign_conflict) == (
        status, comparator, Decimal(numeric) if numeric is not None else None, conflict,
    )


def test_distinguishes_literal_null_escape_and_empty():
    assert [null_decode(cell) for cell in ("", r"\N", r"\\N", "NA", "  ")] == ["", None, r"\N", "NA", "  "]


@pytest.mark.parametrize("payload", [
    b"\xef\xbb\xbfreported_genome_id,reported_other_id\n1,2\n",
    b"reported_genome_id,reported_other_id\n1,\xff\n",
    b"reported_genome_id,reported_genome_id\n1,2\n",
    b"reported_genome_id,reported_other_id\n1\n",
    b'reported_genome_id,reported_other_id\n"unterminated,2\n',
    b"reported_genome_id,reported_other_id\n1,2\x00\n",
    b"reported_genome_id,reported_other_id\n1," + b"x" * 1025,
    b"reported_genome_id,reported_other_id\n" + b"1,2\n" * 101,
])
def test_bad_fixture_syntax_and_budgets(payload):
    with pytest.raises(EvidenceError, match="^ARTIFACT_INVALID$"):
        parse_artifact(payload, approved_fixture("crosswalk"))


@pytest.mark.parametrize("path", ["../manifest.json", "C:\\outside.csv", "nested/f.csv", "fake.csv:stream"])
def test_artifact_path_escape_rejected(path):
    with pytest.raises(EvidenceError, match="^ARTIFACT_INVALID$"):
        bounded_bytes(path, 20)
