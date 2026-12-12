"""Unwired component contracts. A diagnostic receipt can never be a prediction."""
from dataclasses import dataclass
from enum import StrEnum
import json
from typing import Literal, Protocol
from uuid import UUID

from pydantic import BaseModel, ConfigDict, ValidationError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.ml.features import Contract, InputSnapshot
from app.modules.ml.schemas import Prediction


@dataclass(frozen=True, slots=True)
class ModelMetadata:
    model_version_id: UUID
    contract: Contract
    status: Literal["disabled", "retired"]


class Persistence(Protocol):
    """Port only. No session, table registration or implementation in Core."""

    def metadata(self, model_version_id: UUID) -> ModelMetadata | None: ...

    def record(self, *, requested_by: UUID, snapshot: InputSnapshot, result: Prediction) -> None: ...


class Failure(StrEnum):
    UNAVAILABLE = "unavailable"
    BUSY = "busy"
    TIMEOUT = "timeout"
    CRASH = "crash"
    OVERSIZE = "oversize"
    INVALID = "invalid"


class Receipt(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    probe: Literal["ok"]


class Diagnostic(Protocol):
    """The fixed test operation accepts no user data or invocation parameters."""

    def run(self) -> bytes | Failure: ...


MAX_OUTPUT = 32 * 1024
DEADLINE_SECONDS = 15


def _unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate field")
    return result


def validate_receipt(output: bytes) -> Receipt | Failure:
    if not isinstance(output, bytes):
        return Failure.INVALID
    if len(output) > MAX_OUTPUT:
        return Failure.OVERSIZE
    try:
        value = json.loads(output.decode("utf-8"), object_pairs_hook=_unique_object)
        return Receipt.model_validate(value)
    except (ValueError, RecursionError):
        return Failure.INVALID


def check_component(adapter: Diagnostic | None) -> Receipt | Failure:
    if adapter is None:
        return Failure.UNAVAILABLE
    try:
        output = adapter.run()
    except TimeoutError:
        return Failure.TIMEOUT
    except OSError:
        return Failure.UNAVAILABLE
    return output if isinstance(output, Failure) else validate_receipt(output)


def failure_problem(reason: Failure) -> ApiProblem:
    code = ErrorCode.MODEL_TIMEOUT if reason is Failure.TIMEOUT else ErrorCode.MODEL_UNAVAILABLE
    return ApiProblem(503, code, "Execution unavailable")


def validate_result(payload: bytes, *, case_id: UUID, snapshot: InputSnapshot) -> Prediction | Failure:
    """Check an existing DTO envelope only. No evaluator, fallback or persistence call."""
    if not isinstance(payload, bytes):
        return Failure.INVALID
    if len(payload) > MAX_OUTPUT:
        return Failure.OVERSIZE
    try:
        json.loads(payload.decode("utf-8"), object_pairs_hook=_unique_object)
        result = Prediction.model_validate_json(payload, strict=True)
    except (ValidationError, ValueError, RecursionError):
        return Failure.INVALID
    if (result.case_id != case_id or result.model_version_id != snapshot.model_version_id
            or result.input_origin != snapshot.input_origin):
        return Failure.INVALID
    return result
