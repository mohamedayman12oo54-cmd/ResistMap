from datetime import datetime, timedelta, timezone
from decimal import Decimal
from uuid import uuid4

from pydantic import ValidationError
import pytest

from app.core.errors import ApiProblem
from app.modules.evidence.schemas import AST, Flag, Record, Source
from app.modules.evidence.service import ast_dto, record_dto

@pytest.mark.parametrize("kind,wire", [("genome_metadata", "genome"), ("crosswalk", "crosswalk"), ("ast", "ast")])
def test_exact_record_aliases(kind, wire):
    fields = {"id": uuid4(), "release_id": uuid4(), "row_ordinal": 1, "row_sha256": "a" * 64, "record_kind": kind}
    assert record_dto(fields, kind).record_kind == wire
    with pytest.raises(ApiProblem) as error:
        record_dto({**fields, "record_kind": "genomic_finding"}, kind)
    assert error.value.status == 500


def test_decimal_string_uses_fixed_point_without_float_rounding():
    record = Record(id=uuid4(), release_id=uuid4(), row_ordinal=1, record_kind="ast", row_sha256="a" * 64,
                    source_kind="synthetic")
    fields = dict.fromkeys(AST.model_fields)
    fields.update(parsed_value=Decimal("1.234567890123456789E-20"), parse_status="censored",
                  parsed_comparator="<", projection_version="fixture-v1")
    assert ast_dto(fields, record).model_dump(mode="json")["parsed_value"] == "0.00000000000000000001234567890123456789"
    fields["parsed_value"] = Decimal("Infinity")
    with pytest.raises(ValidationError):
        ast_dto(fields, record)


def test_strict_dto_rejects_private_fields_and_normalizes_only_system_time():
    with pytest.raises(ValidationError):
        Source(id=uuid4(), namespace="synthetic", provider_name="synthetic", artifact_locator="private-canary")
    stamp = datetime(2026, 1, 1, 8, 0, tzinfo=timezone(timedelta(hours=2)))
    flag = Flag(id=uuid4(), rule_code="fixture", rule_version="v1", severity="info", detected_at=stamp, summary="Synthetic")
    assert flag.model_dump(mode="json")["detected_at"] == "2026-01-01T06:00:00Z"
