"""Native loopback and dedicated PostgreSQL restart for identity history."""
import socket
import subprocess
import sys

import httpx
import pytest

from app.cli.cluster import Cluster
from test_case_checkpoint import offline
from test_evidence_reads import ok
from test_identity import PURPOSE, created, identity
from tools.verify_lifecycle import wait_for

pytestmark = pytest.mark.integration


def test_native_identity_history_survives_dedicated_restart(identity):
    lab, auth = identity.evidence, identity.auth
    cluster = Cluster()
    system_id = cluster.verify_live()
    with socket.socket() as check:
        check.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        check.bind(("127.0.0.1", auth.settings.api_port))
    process = subprocess.Popen(
        [sys.executable, "-B", "-m", "app.cli.serve", "--profile", "test"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    stopped = False
    try:
        with httpx.Client(base_url=auth.origin, timeout=5, trust_env=False) as client:
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 200)
            headers = identity.login(client)
            capabilities = ok(auth.request(client, "GET", "/capabilities"))
            assert capabilities["data_mode"] == "synthetic_only" and capabilities["genomic"] == "unavailable"
            offline("fixtures", lab, "register")
            offline("import_data", lab, "import")
            release, = ok(auth.request(client, "GET", "/releases", params=PURPOSE))["items"]
            genomes = ok(auth.request(client, "GET", "/genomes", params={**PURPOSE, "release_id": release["id"]}))
            result = created(identity.create(client, headers, genomes["items"][0]["record"]["id"], [release["id"]]))
            assert result["outcome"] == "ambiguous" and result["links"]
            before = identity.state()
            cluster.stop()
            stopped = True
            wait_for(client, process, "live", 200)
            wait_for(client, process, "ready", 503)
            cluster.start()
            stopped = False
            assert cluster.verify_live() == system_id
            wait_for(client, process, "ready", 200)
            identity.login(client)
            assert ok(identity.get(client, result["id"])) == result
            assert identity.state() == before
            print("Native identity checkpoint: original diagnostic and links persisted")
    finally:
        if process.poll() is None:
            process.terminate()
            process.wait(timeout=10)
        if stopped:
            cluster.start()
