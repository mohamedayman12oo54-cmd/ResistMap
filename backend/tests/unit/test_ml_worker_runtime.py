"""Execution boundary checks using a data-free test worker, not scientific predictions."""
import json
import sys
from types import SimpleNamespace

import pytest

from app.modules.ml import runtime as module
from app.modules.ml.failures import Failure
from app.modules.ml.process_env import model_environment


@pytest.fixture
def runtime(tmp_path, monkeypatch):
    worker = tmp_path / 'boundary_worker.py'
    worker.write_text('''import json,sys,time
print(json.dumps({"model_key":"boundary-test","version":"test","sha256":"test","feature_columns":[]}),flush=True)
for line in sys.stdin:
 value=json.loads(line)
 if value.get("hang"):time.sleep(10)
 if value.get("oversize"):print("x"*40000,flush=True)
 else:print(json.dumps({"receipt":"ok"}),flush=True)
''', encoding='utf-8')
    monkeypatch.setattr(module, 'RUNNER', worker)
    state = module.MlRuntime(SimpleNamespace(ml_enabled=True, ml_python=sys.executable,
        ml_timeout_seconds=2, ml_max_output_bytes=32768, ml_max_concurrent=1))
    yield state
    state.close()


def test_worker_reused_and_closed(runtime):
    assert isinstance(runtime._run(['--describe']), bytes)
    worker = runtime._worker
    for _ in range(2):
        assert json.loads(runtime._run([], b'{}')) == {'receipt': 'ok'}
        assert runtime._worker is worker
    runtime.close()
    assert worker.poll() is not None


def test_timeout_releases_capacity(runtime):
    assert isinstance(runtime._run(['--describe']), bytes)
    runtime.timeout = 0.1
    assert runtime._run([], b'{"hang":true}') is Failure.TIMEOUT
    assert runtime._worker is None
    assert isinstance(runtime._run(['--describe']), bytes)
    runtime.timeout = 2
    assert json.loads(runtime._run([], b'{}')) == {'receipt': 'ok'}


def test_oversized_output_rejected(runtime):
    assert isinstance(runtime._run(['--describe']), bytes)
    assert runtime._run([], b'{"oversize":true}') is Failure.OVERSIZE
    assert runtime._worker is None


def test_ready_metadata_does_not_consume_inference_capacity(runtime):
    metadata = runtime._run(['--describe'])
    runtime._slots.acquire()
    try:
        assert runtime._run(['--describe']) == metadata
        assert runtime._run([], b'{}') is Failure.BUSY
    finally:
        runtime._slots.release()


def test_model_environment_excludes_application_secrets(monkeypatch):
    monkeypatch.setenv('DATABASE_URL', 'test-only-secret')
    monkeypatch.setenv('CSRF_HMAC_KEY', 'test-only-secret')
    env = model_environment(sys.executable)
    assert 'DATABASE_URL' not in env
    assert 'CSRF_HMAC_KEY' not in env
    assert env['PYTHONHASHSEED'] == '0'
