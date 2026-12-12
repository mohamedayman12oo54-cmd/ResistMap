import json
from time import monotonic
from uuid import uuid4

from starlette.datastructures import Headers, MutableHeaders
from starlette.requests import ClientDisconnect

from app.core.errors import ErrorCode, failure
from app.core.logging import request_event

HEALTH_PATHS = frozenset({"/api/v1/health/live", "/api/v1/health/ready"})


def _unique_object(fields):
    result = dict(fields)
    if len(result) != len(fields):
        raise ValueError("Duplicate JSON member")
    return result


def _invalid_constant(_value):
    raise ValueError("Invalid JSON constant")


class RequestBoundary:
    def __init__(self, app, settings):
        self.app = app
        self.settings = settings
        self.active = 0
        self.active_health = 0
        self.health_budget = min(2, max(0, settings.max_active_api_requests - 1))
        self.hosts = {
            "localhost", "127.0.0.1",
            f"localhost:{settings.api_port}", f"127.0.0.1:{settings.api_port}",
        }

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request_id = str(uuid4())
        scope.setdefault("state", {})["request_id"] = request_id
        status = 500
        started = False
        start = monotonic()

        async def send_headers(message):
            nonlocal status, started
            if message["type"] == "http.response.start":
                started, status = True, message["status"]
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = request_id
                headers["Cache-Control"] = "no-store"
                headers["X-Content-Type-Options"] = "nosniff"
            await send(message)

        async def reject(status_code, code, message):
            scope["state"]["safe_error_code"] = code
            await failure(status_code, code, message, request_id)(scope, receive, send_headers)

        try:
            headers = Headers(scope=scope)
            if headers.getlist("host") not in [[host] for host in self.hosts]:
                await reject(400, ErrorCode.INVALID_REQUEST, "Invalid host")
                return
            if len(scope["query_string"]) > self.settings.max_query_bytes:
                await reject(400, ErrorCode.INVALID_REQUEST, "Query too large")
                return
            health = scope.get("method") == "GET" and scope.get("path") in HEALTH_PATHS
            ordinary_limit = self.settings.max_active_api_requests - self.health_budget
            if (
                self.active >= self.settings.max_active_api_requests
                or (health and self.health_budget and self.active_health >= self.health_budget)
                or (not health and self.active - self.active_health >= ordinary_limit)
            ):
                await reject(429, ErrorCode.RATE_LIMITED, "Request capacity exceeded")
                return
            self.active += 1
            self.active_health += int(health)
            try:
                encodings = headers.getlist("content-encoding")
                if encodings and (len(encodings) != 1 or encodings[0].lower() != "identity"):
                    await reject(400, ErrorCode.INVALID_REQUEST, "Unsupported content encoding")
                    return
                sizes = headers.getlist("content-length")
                if sizes and (len(sizes) != 1 or not sizes[0].isascii() or not sizes[0].isdigit()):
                    await reject(400, ErrorCode.INVALID_REQUEST, "Invalid content length")
                    return
                if sizes and (len(sizes[0]) > 10 or int(sizes[0]) > self.settings.max_body_bytes):
                    await reject(413, ErrorCode.PAYLOAD_TOO_LARGE, "Payload too large")
                    return

                body = bytearray()
                while True:
                    chunk = await receive()
                    if chunk["type"] == "http.disconnect":
                        return
                    data = chunk.get("body", b"")
                    if len(body) + len(data) > self.settings.max_body_bytes:
                        await reject(413, ErrorCode.PAYLOAD_TOO_LARGE, "Payload too large")
                        return
                    body.extend(data)
                    if not chunk.get("more_body"):
                        break

                if sizes and int(sizes[0]) != len(body):
                    await reject(400, ErrorCode.INVALID_REQUEST, "Content length mismatch")
                    return

                if body and scope.get("method") in {"POST", "PATCH", "PUT"}:
                    types = headers.getlist("content-type")
                    if len(types) != 1 or types[0].partition(";")[0].strip().lower() != "application/json":
                        await reject(400, ErrorCode.INVALID_REQUEST, "Expected a JSON request body")
                        return
                    try:
                        json.loads(body.decode("utf-8"), object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
                    except (UnicodeError, ValueError, RecursionError):
                        await reject(400, ErrorCode.INVALID_REQUEST, "Malformed JSON")
                        return

                replayed = False

                async def replay():
                    nonlocal replayed
                    if replayed:
                        return await receive()
                    replayed = True
                    return {"type": "http.request", "body": bytes(body), "more_body": False}

                await self.app(scope, replay, send_headers)
            finally:
                self.active -= 1
                self.active_health -= int(health)
        except ClientDisconnect:
            return
        except Exception:
            if started:
                raise
            await reject(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure")
        finally:
            request_event(request_id, scope, status, started, round((monotonic() - start) * 1000, 2))
