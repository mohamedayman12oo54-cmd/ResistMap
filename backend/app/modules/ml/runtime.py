"""Process boundary to the isolated ML runner. The API process never imports scikit-learn."""
import json
import subprocess
import threading
from queue import Queue, Empty, Full
from pathlib import Path
from time import monotonic
from uuid import NAMESPACE_URL, UUID, uuid5

from pydantic import BaseModel, ConfigDict

from app.core.logging import logger
from app.modules.ml.schemas import PredictionScores
from app.modules.ml.failures import DEADLINE_SECONDS, MAX_OUTPUT, Failure, failure_problem
from app.modules.ml.process_env import model_environment

RUNNER = Path(__file__).resolve().parents[3] / "ml_runner" / "predict.py"
DESCRIBE_TTL_SECONDS = 30
STARTUP_SECONDS = 60
LIMITATIONS = (
    "Exploratory model trained on public phenotypic AST records; not clinically validated.",
    "Predicts ceftazidime S/I/R from other antibiotics' reported results only. Research use only.",
    "Intermediate (I) is rarely recognised: held-out recall was about 8% (S about 97%, R about 72%).",
    "Scores are model outputs, not calibrated probabilities of clinical outcome.",
)


class RunnerResult(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    model_key: str
    version: str
    predicted_class: str
    scores: PredictionScores


class MlRuntime:
    def __init__(self, settings):
        self.enabled = bool(settings.ml_enabled and settings.ml_python)
        self.python = settings.ml_python
        self.timeout = min(settings.ml_timeout_seconds, DEADLINE_SECONDS)
        self.max_output = min(settings.ml_max_output_bytes, MAX_OUTPUT)
        self._slots = threading.BoundedSemaphore(settings.ml_max_concurrent)
        self._meta = None
        self._checked = -DESCRIBE_TTL_SECONDS
        self._lock = threading.Lock()
        self._worker = None
        self._worker_queue = None
        self._worker_metadata = None
        self._reader = None

    def close(self):
        worker = self._worker
        self._worker = None
        self._worker_metadata = None
        self._worker_queue = None
        self._checked = -DESCRIBE_TTL_SECONDS
        if worker is not None:
            if worker.poll() is None:
                worker.kill()
            try:
                worker.wait(timeout=3)
            except subprocess.TimeoutExpired:
                pass
            for stream in (worker.stdin, worker.stdout):
                if stream is not None:
                    stream.close()
        if self._reader is not None:
            self._reader.join(timeout=1)
            self._reader = None

    @staticmethod
    def _read_output(stream, results, maximum):
        try:
            while True:
                line = stream.readline(maximum + 1)
                if not line:
                    results.put_nowait(Failure.CRASH)
                    return
                if len(line) > maximum:
                    results.put_nowait(Failure.OVERSIZE)
                    return
                results.put_nowait(line)
        except (OSError, ValueError, Full):
            return

    def _start_worker(self):
        self.close()
        results = Queue(maxsize=2)
        worker = subprocess.Popen(
            [self.python, '-I', '-B', str(RUNNER), '--worker'],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            cwd=str(RUNNER.parent), env=model_environment(self.python),
        )
        self._worker, self._worker_queue = worker, results
        self._reader = threading.Thread(target=self._read_output,
            args=(worker.stdout, results, self.max_output), daemon=True)
        self._reader.start()
        try:
            metadata = results.get(timeout=STARTUP_SECONDS)
        except Empty:
            self.close()
            return Failure.TIMEOUT
        if isinstance(metadata, Failure):
            self.close()
            return metadata
        self._worker_metadata = metadata
        return metadata

    def _run(self, args, payload=b""):
        if ('--describe' in args and self._worker is not None
                and self._worker.poll() is None and self._worker_metadata is not None):
            return self._worker_metadata
        if not self._slots.acquire(blocking=False):
            return Failure.BUSY
        try:
            alive = self._worker is not None and self._worker.poll() is None
            if '--describe' in args:
                return self._worker_metadata if alive else self._start_worker()
            if not alive or self._worker_queue is None:
                self.close()
                return Failure.UNAVAILABLE
            if not self._worker_queue.empty():
                self.close()
                return Failure.INVALID
            self._worker.stdin.write(payload + b'\n')
            self._worker.stdin.flush()
            try:
                output = self._worker_queue.get(timeout=self.timeout)
            except Empty:
                self.close()
                return Failure.TIMEOUT
            if isinstance(output, Failure):
                self.close()
            return output
        except (OSError, ValueError):
            self.close()
            return Failure.UNAVAILABLE
        finally:
            self._slots.release()

    def metadata(self):
        """Runner metadata, or None when disabled or unavailable. Cached briefly."""
        if not self.enabled:
            return None
        with self._lock:
            if monotonic() - self._checked < DESCRIBE_TTL_SECONDS:
                return self._meta
            out = self._run(["--describe"])
            self._checked = monotonic()
            self._meta = None
            if isinstance(out, bytes):
                try:
                    meta = json.loads(out)
                    meta["model_version_id"] = uuid5(NAMESPACE_URL, f"resistmap:model:{meta['model_key']}:{meta['version']}:{meta['sha256']}")
                    self._meta = meta
                except (ValueError, KeyError):
                    logger.warning("ml runner returned invalid metadata")
            else:
                logger.warning("ml runner unavailable: %s", out.value)
            return self._meta

    def capability(self):
        if not self.enabled:
            return "disabled"
        return "available" if self.metadata() is not None else "unavailable"

    def predict(self, features):
        meta = self.metadata()
        if meta is None:
            raise failure_problem(Failure.UNAVAILABLE)
        out = self._run([], json.dumps({"features": features}, separators=(",", ":")).encode())
        if isinstance(out, Failure):
            raise failure_problem(out)
        try:
            result = RunnerResult.model_validate_json(out)
        except ValueError:
            raise failure_problem(Failure.INVALID) from None
        if (result.model_key, result.version) != (meta["model_key"], meta["version"]):
            raise failure_problem(Failure.INVALID)
        return result

    def model_version_id(self) -> UUID | None:
        meta = self.metadata()
        return meta["model_version_id"] if meta else None
