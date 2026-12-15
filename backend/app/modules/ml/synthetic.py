"""Authenticated local smoke-test interface, separate from case predictions."""
import subprocess
import tempfile
from pathlib import Path
from threading import BoundedSemaphore
from typing import Literal

from fastapi import APIRouter, Request
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.router import CurrentPrincipal, WritePrincipal
from app.modules.ml.process_env import model_environment

router = APIRouter(tags=['synthetic-model-test'])
slot = BoundedSemaphore(1)
runner = Path(__file__).resolve().parents[3] / 'ml_runner/synthetic.py'


class SyntheticInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    scenario: Literal['all_S', 'all_R', 'mixed']


class Scores(BaseModel):
    model_config = ConfigDict(extra='forbid')
    S: float = Field(ge=0, le=1, allow_inf_nan=False)
    I: float = Field(ge=0, le=1, allow_inf_nan=False)
    R: float = Field(ge=0, le=1, allow_inf_nan=False)


class SyntheticResult(BaseModel):
    model_config = ConfigDict(extra='forbid')
    scenario: Literal['all_S', 'all_R', 'mixed']
    model: Literal['Logistic Regression']
    feature_count: Literal[31]
    predicted_class: Literal['S', 'I', 'R']
    scores: Scores
    input: dict[str, Literal['S', 'I', 'R']]
    synthetic_only: Literal[True]
    artifact_sha256: Literal['8f82e3f98cf7dda8047b4da0838ece5c05733258b51b7843f7d9c33276c817c3']


@router.get('/lab/synthetic-model')
def metadata(request: Request, principal: CurrentPrincipal):
    enabled = bool(request.app.state.settings.synthetic_model_python)
    return {'enabled': enabled, 'synthetic_only': True, 'model': 'Logistic Regression',
            'scenarios': ['all_S', 'all_R', 'mixed'] if enabled else []}


@router.post('/lab/synthetic-predictions', response_model=SyntheticResult)
def predict(payload: SyntheticInput, request: Request, principal: WritePrincipal):
    state = request.app.state
    executable = state.settings.synthetic_model_python
    if not executable:
        raise ApiProblem(503, ErrorCode.FEATURE_DISABLED, 'Synthetic model test is disabled')
    if not Path(executable).is_absolute() or not Path(executable).is_file():
        raise ApiProblem(503, ErrorCode.MODEL_UNAVAILABLE, 'Model environment unavailable')
    if not slot.acquire(blocking=False):
        raise ApiProblem(429, ErrorCode.RATE_LIMITED, 'Model test is busy')
    try:
        # No database URLs, credentials or runtime configuration enter the child.
        env = model_environment(executable)
        with tempfile.TemporaryFile() as output, tempfile.TemporaryFile() as errors:
            process = subprocess.Popen([executable, '-I', '-B', str(runner)], stdin=subprocess.PIPE,
                                       stdout=output, stderr=errors, env=env, cwd=runner.parent)
            try:
                process.communicate(payload.model_dump_json().encode(), timeout=45)
            except subprocess.TimeoutExpired:
                process.kill()
                process.communicate()
                raise ApiProblem(503, ErrorCode.MODEL_TIMEOUT, 'Model test timed out') from None
            output.seek(0)
            raw = output.read(32769)
        if process.returncode or len(raw) > 32768:
            raise ApiProblem(503, ErrorCode.MODEL_UNAVAILABLE, 'Model test failed')
        result = SyntheticResult.model_validate_json(raw)
        if result.scenario != payload.scenario or len(result.input) != 31 or abs(sum(result.scores.model_dump().values()) - 1) > 1e-6:
            raise ApiProblem(503, ErrorCode.MODEL_UNAVAILABLE, 'Invalid model result')
        with state.database.transaction() as tx:
            state.access.revalidate_principal(tx, principal)
        return result
    except (OSError, ValidationError, ValueError):
        raise ApiProblem(503, ErrorCode.MODEL_UNAVAILABLE, 'Model test unavailable') from None
    finally:
        slot.release()
