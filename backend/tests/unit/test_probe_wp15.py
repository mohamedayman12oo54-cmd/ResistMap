"""Test-only process lifecycle probes. No prediction implementation or model data."""
from uuid import uuid4

from pydantic import ValidationError
import pytest

from app.core.errors import ApiProblem
from app.modules.ml.schemas import FEATURE_SCHEMA, PredictionInput
from app.modules.ml.service import Receipt, check_component
from tests.unit.diagnostic_adapter import SLOT, FixedProbe, Mode


def probe(mode, timeout=15):
    result = check_component(FixedProbe(Mode(mode), timeout))
    return result.probe if isinstance(result, Receipt) else result.value


@pytest.mark.parametrize("mode", ["timeout", "crash", "oversize", "invalid"])
def test_probe_reaps_and_releases_slot(mode):
    with SLOT:
        assert probe(mode) == "busy"
    assert probe(mode, .25 if mode == "timeout" else 15) == mode
    assert probe("ok") == "ok"


def test_disabled_envelope_validation():
    names = tuple(FEATURE_SCHEMA["properties"])
    base = dict(model_version_id=uuid4(), input_origin="user_asserted")
    for invalid in ({"unknown": "S"}, {"ceftazidime": "I"}, {names[0]: "bad"}):
        with pytest.raises(ValidationError):
            PredictionInput(features=invalid, **base)
    with pytest.raises(ApiProblem) as error:
        PredictionInput(features=dict.fromkeys(names), **base)
    assert error.value.status == 422
