"""Strict textual inputs shared by the evidence and research routers."""
import re
from typing import Annotated
from urllib.parse import unquote_to_bytes
from uuid import UUID

from fastapi import Query
from pydantic import BeforeValidator

from app.core.errors import ApiProblem, ErrorCode

DECIMAL_INTEGER = re.compile(r"[0-9]+")
UUID_TEXT = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")
BAD_ESCAPE = re.compile(rb"%(?![0-9a-fA-F]{2})")
VERSION = re.compile(r'"([1-9][0-9]*)"')


def _integer(value):
    if not isinstance(value, str) or DECIMAL_INTEGER.fullmatch(value) is None:
        raise ValueError("Expected an unsigned decimal integer")
    return int(value)


def _uuid(value):
    if not isinstance(value, str) or UUID_TEXT.fullmatch(value) is None:
        raise ValueError("Expected a hyphenated UUID")
    return UUID(value)


UUIDInput = Annotated[UUID, BeforeValidator(_uuid)]
Limit = Annotated[int, Query(ge=1, le=100), BeforeValidator(_integer)]
Offset = Annotated[int, Query(ge=0, le=1000000), BeforeValidator(_integer)]


def valid_text(value):
    if "\x00" in value:
        raise ValueError("Invalid text")
    value.encode("utf-8", errors="strict")
    return value


def unique_items(values):
    if len(values) != len(set(values)):
        raise ValueError("Expected unique values")
    return values


def validate_query(request, path, allowed, *, repeatable=()):
    request.state.route_template = "/api/v1" + path
    raw = request.scope["query_string"]
    try:
        decoded = unquote_to_bytes(raw).decode("utf-8")
        if not raw.isascii() or BAD_ESCAPE.search(raw) or "\x00" in decoded:
            raise ValueError("Invalid encoding")
    except ValueError:
        raise ApiProblem(400, ErrorCode.INVALID_REQUEST, "Malformed query") from None
    for key in request.query_params:
        if key not in allowed or (key not in repeatable and len(request.query_params.getlist(key)) != 1):
            raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "Invalid request fields")


def expected_version(request):
    values = request.headers.getlist("if-match")
    if not values:
        raise ApiProblem(428, ErrorCode.PRECONDITION_REQUIRED, "If-Match required")
    match = VERSION.fullmatch(values[0]) if len(values) == 1 else None
    if match is None:
        raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "Invalid If-Match")
    return match[1]
