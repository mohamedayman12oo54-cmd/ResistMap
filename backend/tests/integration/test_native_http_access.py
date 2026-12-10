import socket
import subprocess
import sys
from http.cookies import SimpleCookie
from time import monotonic, sleep

import httpx
import pytest

pytestmark = pytest.mark.integration


def test_native_loopback_authentication_and_malformed_transport(auth_lab):
    lab = auth_lab
    name, _ = lab.create("native")
    with socket.socket() as available:
        available.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        available.bind(("127.0.0.1", 8000))
    process = subprocess.Popen(
        [sys.executable, "-B", "-m", "app.cli.serve", "--profile", "test"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        with httpx.Client(base_url=lab.origin, trust_env=False, timeout=4) as client:
            deadline = monotonic() + 15
            while monotonic() < deadline and process.poll() is None:
                try:
                    ready = client.get("/api/v1/health/ready")
                    if ready.status_code == 200:
                        break
                except httpx.TransportError:
                    pass
                sleep(0.15)
            else:
                pytest.fail("Disposable native backend did not become ready")
            login = lab.login(client, name)
            assert login.status_code == 200
            assert SimpleCookie(login.headers["set-cookie"])["rm_session"]["path"] == "/api/v1"
            me = lab.request(client, "GET", "/auth/me")
            assert me.status_code == 200 and me.json() == login.json()
            assert lab.request(client, "GET", "/capabilities").json()["data_mode"] == "synthetic_only"
            malformed = lab.request(
                client, "POST", "/auth/login", content=b"{",
                headers={"Origin": lab.origin, "Content-Type": "application/json"},
            )
            assert malformed.status_code == 400 and malformed.json()["code"] == "INVALID_REQUEST"
            logout = lab.request(client, "POST", "/auth/logout", headers={
                "Origin": lab.origin, "X-CSRF-Token": me.json()["csrf_token"],
            })
            assert logout.status_code == 204 and logout.content == b""
        with socket.create_connection(("127.0.0.1", 8000), timeout=4) as raw:
            raw.sendall(b"invalid request line\r\n\r\n")
            response = b""
            while b"\r\n\r\n" not in response and len(response) < 4096:
                chunk = raw.recv(1024)
                if not chunk:
                    break
                response += chunk
        headers = response.partition(b"\r\n\r\n")[0].lower()
        assert b" 400 " in headers.splitlines()[0]
        assert b"content-type: text/plain" in headers and b"x-request-id:" not in headers
        print("Native HTTP: login/me/capabilities 200, logout 204, malformed JSON JSON 400, malformed request line plain 400")
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)
