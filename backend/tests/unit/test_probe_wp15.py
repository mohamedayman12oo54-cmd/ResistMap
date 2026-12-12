"""Test-only process lifecycle probes. No prediction implementation or model data."""
import json
import os
from pathlib import Path
from subprocess import DEVNULL, PIPE, Popen, TimeoutExpired
import sys
from threading import BoundedSemaphore
from time import monotonic
from uuid import uuid4

from pydantic import ValidationError
import pytest

from app.core.errors import ApiProblem
from app.modules.ml.schemas import FEATURE_SCHEMA, PredictionInput

SLOT = BoundedSemaphore(1)
LIMIT = 32768


def probe(mode, timeout=15):
    if not SLOT.acquire(blocking=False):
        return "busy"
    try:
        end = monotonic() + timeout
        argv = [sys.executable, "-I", "-B", str(Path(__file__).with_name("synthetic_probe.py")), mode]
        env = {key: os.environ[key] for key in ("SystemRoot", "WINDIR") if key in os.environ}
        with Popen(argv, env=env, stdin=DEVNULL, stdout=PIPE, stderr=DEVNULL, shell=False) as child:
            # Fixed child writes at most LIMIT+1. Drain concurrently with a bounded wait.
            try:
                output, _ = child.communicate(timeout=max(0, end - monotonic()))
            except TimeoutExpired:
                child.kill()
                child.wait(timeout=3)
                return "timeout"
            if child.returncode:
                return "crash"
            if len(output) > LIMIT:
                return "oversize"
            try:
                return "ok" if json.loads(output) == {"probe": "ok"} else "invalid"
            except ValueError:
                return "invalid"
    finally:
        SLOT.release()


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
