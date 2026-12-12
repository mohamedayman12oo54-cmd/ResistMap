"""Test-only adapter for the fixed, data-free WP-15 child. No process isolation claim."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from enum import StrEnum
import os
from pathlib import Path
from subprocess import DEVNULL, PIPE, Popen, TimeoutExpired
import sys
from threading import BoundedSemaphore
from time import monotonic

from app.modules.ml.service import DEADLINE_SECONDS, MAX_OUTPUT, Failure

SLOT = BoundedSemaphore(1)
_CHILD = Path(__file__).with_name("synthetic_probe.py").resolve()


class Mode(StrEnum):
    OK = "ok"
    INVALID = "invalid"
    CRASH = "crash"
    OVERSIZE = "oversize"
    TIMEOUT = "timeout"


@dataclass(frozen=True, slots=True)
class FixedProbe:
    mode: Mode
    timeout: float = DEADLINE_SECONDS

    def __post_init__(self):
        if not isinstance(self.mode, Mode) or not 0 < self.timeout <= DEADLINE_SECONDS:
            raise ValueError("Invalid probe configuration")

    def run(self) -> bytes | Failure:
        if not SLOT.acquire(blocking=False):
            return Failure.BUSY
        try:
            end = monotonic() + self.timeout
            argv = [sys.executable, "-I", "-B", str(_CHILD), self.mode.value]
            env = {k: os.environ[k] for k in ("SystemRoot", "WINDIR") if k in os.environ}
            with Popen(argv, stdin=DEVNULL, stdout=PIPE, stderr=DEVNULL, shell=False, env=env) as child:
                # The single trusted child never starts descendants. Reap it before joining
                # the reader so a timed-out child cannot hold the pipe open during shutdown.
                with ThreadPoolExecutor(max_workers=1) as reader:
                    try:
                        pending = reader.submit(child.stdout.read, MAX_OUTPUT + 1)
                        data = pending.result(timeout=max(0, end - monotonic()))
                        if len(data) > MAX_OUTPUT:
                            return Failure.OVERSIZE
                        code = child.wait(timeout=max(0, end - monotonic()))
                        if monotonic() > end:
                            return Failure.TIMEOUT
                        return Failure.CRASH if code else data
                    except (TimeoutExpired, TimeoutError):
                        return Failure.TIMEOUT
                    finally:
                        if child.poll() is None:
                            child.kill()
                        child.wait()
        finally:
            SLOT.release()
