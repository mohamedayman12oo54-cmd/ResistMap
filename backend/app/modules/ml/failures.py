"""Failure vocabulary shared by the unwired component contracts and the live runner adapter."""
from enum import StrEnum

from app.core.errors import ApiProblem, ErrorCode

MAX_OUTPUT = 32 * 1024
DEADLINE_SECONDS = 15


class Failure(StrEnum):
    UNAVAILABLE = "unavailable"
    BUSY = "busy"
    TIMEOUT = "timeout"
    CRASH = "crash"
    OVERSIZE = "oversize"
    INVALID = "invalid"


def failure_problem(reason: Failure) -> ApiProblem:
    code = ErrorCode.MODEL_TIMEOUT if reason is Failure.TIMEOUT else ErrorCode.MODEL_UNAVAILABLE
    return ApiProblem(503, code, "Execution unavailable")
