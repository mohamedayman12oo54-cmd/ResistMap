"""Contract-only checks. No model, persistence or wired inference service."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from uuid import UUID

import pytest
from pydantic import ValidationError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.ml.features import candidate_contract, prepare_input
from app.modules.ml.schemas import FEATURE_SCHEMA, Prediction, PredictionInput
from app.modules.ml.service import (
    MAX_OUTPUT, Failure, Receipt, check_component, failure_problem, validate_receipt, validate_result,
)
from tests.unit.diagnostic_adapter import FixedProbe, Mode


VERSION = UUID(int=1)
CASE = UUID(int=2)


def request_dto(features):
    return PredictionInput(model_version_id=VERSION, input_origin="user_asserted", features=features)


def test_candidate_is_distinct_from_runtime_order():
    root = Path(__file__).resolve().parents[3]
    contract = json.loads((root / "docs/resistmap/04_backend_architecture/BE-04_ML_Feature_Contract.json").read_bytes())
    names = candidate_contract().columns
    assert list(names) == contract["feature_columns"]
    assert set(names) == FEATURE_SCHEMA["properties"].keys()
    assert len(names) == len(set(names)) == 31
    assert candidate_contract().status == "candidate_not_runtime_verified"
    assert candidate_contract().missing == "missing"


@pytest.mark.parametrize("value", ["S", "I", "R"])
def test_sparse_snapshot_round_trip(value):
    names = candidate_contract().columns
    fields = {names[0]: value, names[-1]: None}
    dto = request_dto(dict(reversed(list(fields.items()))))
    snap = prepare_input(dto)
    assert snap == prepare_input(request_dto(fields))
    assert tuple(f.name for f in snap.fields) == names
    assert snap.fields[0].supplied and not snap.fields[0].missing
    assert snap.fields[-1].supplied and snap.fields[-1].missing
    assert all(f.missing and not f.supplied for f in snap.fields[1:-1])
    expected = request_dto(fields).model_dump_json().encode()
    assert snap.encoded() == expected
    assert PredictionInput.model_validate_json(expected) == dto
    assert snap.input_sha256 == sha256(expected).hexdigest()
    dto.features.pop(names[-1])
    assert snap.input_sha256 != prepare_input(dto).input_sha256
    assert snap.encoded() == expected


@pytest.mark.parametrize("bad", ["s", "", "missing", False, 1])
def test_recheck_mutated_mapping(bad):
    name = candidate_contract().columns[0]
    dto = request_dto({name: "I"})
    dto.features[name] = bad
    with pytest.raises(ValidationError):
        prepare_input(dto)


def test_no_fallback():
    name = candidate_contract().columns[0]
    for features in ({}, {name: None}):
        with pytest.raises(ApiProblem) as err:
            request_dto(features)
        assert err.value.code == ErrorCode.INSUFFICIENT_INPUT
    with pytest.raises(ValidationError):
        request_dto({"unknown": "I"})
    assert check_component(None) is Failure.UNAVAILABLE


@pytest.mark.parametrize("invalid", [
    b"", b"\xff", b'{"probe":"ok","probe":"ok"}', b'{"probe":"ok","extra":0}', b'["ok"]', b"null",
])
def test_invalid_receipt(invalid):
    assert validate_receipt(invalid) is Failure.INVALID


def test_receipt_boundary_and_repeatability():
    payload = b'{"probe":"ok"}'.ljust(MAX_OUTPUT)
    expected = Receipt(probe="ok")
    assert validate_receipt(payload) == expected
    assert validate_receipt(payload + b" ") is Failure.OVERSIZE
    probe = FixedProbe(Mode.OK)
    assert check_component(probe) == check_component(probe) == expected
    for invalid in (0, -1, 16):
        with pytest.raises(ValueError):
            FixedProbe(Mode.OK, invalid)
    with pytest.raises(ValueError):
        FixedProbe("other")


@pytest.mark.parametrize("error,reason", [(OSError, Failure.UNAVAILABLE), (TimeoutError, Failure.TIMEOUT)])
def test_unavailable_component(error, reason):
    class Failed:
        def run(self):
            raise error

    assert check_component(Failed()) is reason
    problem = failure_problem(reason)
    assert problem.status == 503
    assert problem.code == (ErrorCode.MODEL_TIMEOUT if error is TimeoutError else ErrorCode.MODEL_UNAVAILABLE)


def test_wire_shape_and_context_are_required():
    # Static DTO fixture only. No class is computed or supplied by the diagnostic.
    snap = prepare_input(request_dto({candidate_contract().columns[0]: "I"}))
    wire = dict(id=str(UUID(int=3)), case_id=str(CASE), model_version_id=str(VERSION),
                input_origin="user_asserted", target_antibiotic="ceftazidime",
                predicted_class="S", scores=None, limitations=["DTO test only"],
                created_at="2026-01-01T00:00:00Z")

    def check(raw):
        return validate_result(raw, snapshot=snap, case_id=CASE)

    assert check(json.dumps(wire).encode()) == Prediction.model_validate(wire)
    for change in (dict(case_id=str(VERSION)), dict(model_version_id=str(CASE)), dict(extra=1),
                   dict(input_origin="source_referenced"), dict(predicted_class="?"), dict(scores={})):
        assert check(json.dumps(wire | change).encode()) is Failure.INVALID
    assert check(b'{"probe":"ok"}') is Failure.INVALID
    assert check(b"x" * (MAX_OUTPUT + 1)) is Failure.OVERSIZE


def test_released_application_imports_no_execution_components():
    subprocess.run([sys.executable, "-B", "-c",
                    "import sys, app.main; assert not {'app.modules.ml.service', 'app.modules.ml.features', "
                    "'tests.unit.diagnostic_adapter'}.intersection(sys.modules)"],
                   cwd=Path(__file__).resolve().parents[2], check=True, timeout=15)
