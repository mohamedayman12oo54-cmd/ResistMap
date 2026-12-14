"""Local account round trip through the sibling Vite project and disposable DB."""
import shutil
import subprocess
import threading
from pathlib import Path
from time import monotonic, sleep

import httpx
import pytest
import uvicorn

from app.main import create_app


@pytest.mark.integration
def test_frontend_accounts(auth_lab):
    frontend = Path(__file__).resolve().parents[3] / "frontend"
    vite = frontend / "node_modules/vite/bin/vite.js"
    node = shutil.which("node")
    if not node or not vite.exists():
        pytest.skip("Requires the local frontend with dependencies installed")
    lab = auth_lab
    origin = "http://127.0.0.1:5173"
    name, _ = lab.create("frontend")
    server = uvicorn.Server(uvicorn.Config(create_app(lab.settings), host="127.0.0.1",
                                          port=8000, access_log=False, proxy_headers=False))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    proxy = None
    try:
        deadline = monotonic() + 90
        while not server.started and thread.is_alive() and monotonic() < deadline:
            sleep(.2)
        assert server.started
        proxy = subprocess.Popen([node, vite, "--strictPort"], cwd=frontend)
        with httpx.Client(base_url=origin, trust_env=False, timeout=15) as client:
            deadline = monotonic() + 90
            while proxy.poll() is None and monotonic() < deadline:
                try:
                    if client.get("/status.html").status_code == 200:
                        break
                except httpx.TransportError:
                    pass
                sleep(.3)
            else:
                pytest.fail("Vite unavailable")
            assert proxy.poll() is None
            assert lab.request(client, "GET", "/health/live").json() == {"status": "ok"}
            login = lab.login(client, name, headers={"Origin": origin})
            assert login.status_code == 200
            me = lab.request(client, "GET", "/auth/me")
            assert me.status_code == 200
            assert me.json()["user"]["username"] == name
            response = lab.request(client, "POST", "/auth/logout", headers={
                "Origin": origin, "X-CSRF-Token": me.json()["csrf_token"],
            })
            assert response.status_code == 204
            assert lab.request(client, "GET", "/auth/me").status_code == 401
    finally:
        if proxy is not None and proxy.poll() is None:
            proxy.terminate()
            proxy.wait(timeout=20)
        server.should_exit = True
        thread.join(timeout=30)
