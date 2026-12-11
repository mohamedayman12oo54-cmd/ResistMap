from enum import StrEnum

from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field


class ErrorCode(StrEnum):
    INVALID_REQUEST = "INVALID_REQUEST"
    AUTH_REQUIRED = "AUTH_REQUIRED"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    FORBIDDEN = "FORBIDDEN"
    NOT_FOUND = "NOT_FOUND"
    CSRF_INVALID = "CSRF_INVALID"
    STATE_CONFLICT = "STATE_CONFLICT"
    VERSION_CONFLICT = "VERSION_CONFLICT"
    PRECONDITION_REQUIRED = "PRECONDITION_REQUIRED"
    VALIDATION_FAILED = "VALIDATION_FAILED"
    INSUFFICIENT_INPUT = "INSUFFICIENT_INPUT"
    FEATURE_DISABLED = "FEATURE_DISABLED"
    MODEL_UNAVAILABLE = "MODEL_UNAVAILABLE"
    MODEL_TIMEOUT = "MODEL_TIMEOUT"
    DEPENDENCY_UNAVAILABLE = "DEPENDENCY_UNAVAILABLE"
    RATE_LIMITED = "RATE_LIMITED"
    SCOPE_TOO_BROAD = "SCOPE_TOO_BROAD"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    PAYLOAD_TOO_LARGE = "PAYLOAD_TOO_LARGE"


class ErrorDetail(BaseModel):
    model_config = ConfigDict(extra="forbid")

    field: str = Field(max_length=100)
    reason: str = Field(max_length=200)


class Error(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: ErrorCode
    message: str = Field(max_length=1000)
    request_id: str = Field(max_length=100)
    details: list[ErrorDetail]


class ApiProblem(Exception):
    def __init__(self, status, code, message, *, retry_after=1):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.retry_after = retry_after


def failure(status: int, code: ErrorCode, message: str, request_id: str, *, retry_after=1):
    payload = Error(code=code, message=message, request_id=request_id, details=[])
    headers = {"Retry-After": str(retry_after)} if status == 429 else {}
    return JSONResponse(payload.model_dump(mode="json"), status_code=status, headers=headers)
