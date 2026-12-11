import asyncio
from concurrent.futures import ThreadPoolExecutor

from argon2 import Type, extract_parameters
from fastapi.testclient import TestClient
import pytest

from app.core.errors import ApiProblem
from app.core.rate_limit import RateLimiter
from app.core.request_context import RequestBoundary
from app.core.security import normalized_username
from app.main import create_app
from app.modules.access.passwords import Passwords
from app.modules.access.service import Principal, require_role
from uuid import uuid4


@pytest.mark.parametrize("length", [14, 1025])
def test_operator_password_invalid_lengths(length):
    with pytest.raises(ValueError):
        Passwords(dummy=False).hash("a" * length)


@pytest.mark.parametrize("length", [15, 1024])
def test_operator_password_boundaries_keep_exact_bytes(length):
    password = " " + "a" * (length - 2) + " "
    passwords = Passwords()
    stored = passwords.hash(password)
    assert extract_parameters(stored).type is Type.ID
    assert passwords.verify(stored, password)
    assert not passwords.verify(stored, password.strip())
    assert normalized_username("  ＬＯＣＡＬ-TEST  ") == "local-test"


def test_role_check_defaults_to_deny():
    principal = Principal(uuid4(), "synthetic", "admin", uuid4())
    require_role(principal, "admin")
    for allowed in ((), ("researcher",)):
        with pytest.raises(ApiProblem) as denied:
            require_role(principal, *allowed)
        assert denied.value.status == 403


def test_rolling_rate_limits_atomic_capacity_and_ttl():
    now = [30.0]
    limiter = RateLimiter(2, clock=lambda: now[0])
    for _ in range(5):
        limiter.check(("name", "first", 5), ("peer", "one", 20))
    with pytest.raises(ApiProblem) as full:
        limiter.check(("name", "first", 5), ("peer", "one", 20))
    assert full.value.retry_after == 60
    assert len(next(bucket for key, bucket in limiter.buckets.items() if key[0] == "peer")) == 5
    with pytest.raises(ApiProblem) as capacity:
        limiter.check(("name", "second", 5), ("peer", "one", 20))
    assert capacity.value.retry_after > 0 and len(limiter.buckets) == 2
    now[0] += 59.5
    with pytest.raises(ApiProblem) as near:
        limiter.check(("name", "second", 5))
    assert near.value.retry_after == 1
    now[0] += 0.5
    limiter.check(("name", "second", 5))
    assert len(limiter.buckets) == 1


@pytest.mark.parametrize("budget", [5, 20, 120])
def test_exact_concurrent_budget(budget):
    limiter = RateLimiter(10000, clock=lambda: 100.0)

    def attempt(_):
        try:
            limiter.check(("key", "one", budget))
            return True
        except ApiProblem as error:
            assert error.status == 429 and error.retry_after > 0
            return False

    with ThreadPoolExecutor(12) as executor:
        assert sum(executor.map(attempt, range(budget + 12))) == budget
    assert len(limiter.buckets) == 1


def test_health_can_use_reserved_capacity(local_settings):
    async def run():
        ordinary_entered = asyncio.Event()
        health_entered = asyncio.Event()
        release = asyncio.Event()
        entered = 0

        async def downstream(scope, receive, send):
            nonlocal entered
            await receive()
            if scope["path"] == "/api/v1/health/live":
                health_entered.set()
            else:
                entered += 1
                if entered == 14:
                    ordinary_entered.set()
            await release.wait()
            await send({"type": "http.response.start", "status": 200, "headers": []})
            await send({"type": "http.response.body", "body": b""})

        app = RequestBoundary(downstream, local_settings)

        async def call(path):
            output = []
            async def receive():
                return {"type": "http.request", "body": b"", "more_body": False}
            async def send(message):
                output.append(message)
            await app({
                "type": "http", "method": "GET", "path": path, "query_string": b"",
                "headers": [(b"host", b"127.0.0.1:8000")],
            }, receive, send)
            return output[0]["status"]

        requests = [asyncio.create_task(call("/ordinary")) for _ in range(14)]
        await asyncio.wait_for(ordinary_entered.wait(), 2)
        assert await call("/ordinary") == 429
        health = asyncio.create_task(call("/api/v1/health/live"))
        await asyncio.wait_for(health_entered.wait(), 2)
        release.set()
        assert await health == 200
        assert await asyncio.gather(*requests) == [200] * 14

    asyncio.run(run())


def test_raw_ingress_exact_adjacent_and_chunked(local_settings):
    origin = "http://127.0.0.1:8000"

    def chunks(length):
        while length:
            emitted = min(8192, length)
            yield b"x" * emitted
            length -= emitted

    with TestClient(create_app(local_settings), base_url=origin) as client:
        for length, status in ((4095, 200), (4096, 200), (4097, 400)):
            assert client.get("/api/v1/health/live?" + ("x" * length)).status_code == status
        for length, status in ((65535, 200), (65536, 200), (65537, 413)):
            response = client.request("GET", "/api/v1/health/live", content=chunks(length))
            assert response.status_code == status
        oversized = client.request("GET", "/api/v1/health/live", content=b"x" * 65537)
        assert oversized.status_code == 413 and oversized.json()["code"] == "PAYLOAD_TOO_LARGE"
        assert client.get("/api/v1/health/live", headers={"Content-Encoding": "gzip"}).status_code == 400
        assert client.get("/api/v1/health/live", headers={"Host": "unapproved.invalid"}).status_code == 400


@pytest.mark.parametrize(("body", "code"), [
    (b'{"username":', "INVALID_REQUEST"),
    (b'{"username":"a","username":"b","password":"x"}', "INVALID_REQUEST"),
    (b'{"username":42,"password":"passphrase"}', "VALIDATION_FAILED"),
    (b'{"username":"valid","password":42}', "VALIDATION_FAILED"),
    (b'{"username":"valid","password":"password","extra":1}', "VALIDATION_FAILED"),
    (b'{"username":"","password":"password"}', "VALIDATION_FAILED"),
    (b'{"username":"valid"}', "VALIDATION_FAILED"),
])
def test_login_syntax_and_strict_dto(local_settings, body, code):
    with TestClient(create_app(local_settings), base_url="http://127.0.0.1:8000") as client:
        response = client.post("/api/v1/auth/login", content=body, headers={
            "Content-Type": "application/json", "Origin": "http://127.0.0.1:8000",
        })
        assert response.status_code == (400 if code == "INVALID_REQUEST" else 422)
        assert response.json()["code"] == code and response.json()["details"] == []
