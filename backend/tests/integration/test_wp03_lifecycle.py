import subprocess
import sys

import pytest

pytestmark = pytest.mark.integration


def test_evidence_survives_verified_dedicated_restart(evidence_lab):
    lab = evidence_lab
    lab.register("crosswalk")
    receipt = lab.run("crosswalk")
    completed = subprocess.run(
        [sys.executable, "-B", "-m", "tools.verify_lifecycle", "--restart-dedicated"],
        capture_output=True, text=True, timeout=100,
    )
    assert completed.returncode == 0
    assert "Real HTTP live: 200" in completed.stdout
    assert "Real HTTP ready: 503" in completed.stdout
    assert '"restart_persistence": "PASS"' in completed.stdout
    replay = lab.run("crosswalk")
    assert replay.replay and replay.run_id == receipt.run_id and replay.row_count == receipt.row_count
    print(completed.stdout, end="")
    print("Evidence snapshot survived dedicated restart with the same replay receipt")
