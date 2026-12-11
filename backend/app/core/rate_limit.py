from collections import OrderedDict, deque
from hashlib import sha256
from math import ceil
from threading import Lock
from time import monotonic

from app.core.errors import ApiProblem, ErrorCode


class RateLimiter:
    """Atomic sliding windows sharing a fixed number of TTL-evicted keys."""

    def __init__(self, max_keys: int, clock=monotonic):
        self.max_keys = max_keys
        self.clock = clock
        self.buckets = OrderedDict()
        self.lock = Lock()

    def check(self, *limits: tuple[str, str, int]):
        # Hash identifiers so the bounded process-local state holds no raw user input.
        keys = [(scope, sha256(value.encode("utf-8", errors="surrogatepass")).digest(), limit)
                for scope, value, limit in limits]
        with self.lock:
            now = self.clock()
            cutoff = now - 60
            while self.buckets and next(iter(self.buckets.values()))[-1] <= cutoff:
                self.buckets.popitem(last=False)
            delays = []
            missing = 0
            for scope, digest, limit in keys:
                bucket = self.buckets.get((scope, digest))
                if bucket is None:
                    missing += 1
                    continue
                while bucket and bucket[0] <= cutoff:
                    bucket.popleft()
                if len(bucket) >= limit:
                    delays.append(bucket[0] + 60 - now)
            if missing + len(self.buckets) > self.max_keys:
                delays.append(next(iter(self.buckets.values()))[-1] + 60 - now if self.buckets else 60)
            if delays:
                raise ApiProblem(
                    429, ErrorCode.RATE_LIMITED, "Rate limit exceeded",
                    retry_after=max(1, ceil(max(delays))),
                )
            for scope, digest, _ in keys:
                key = scope, digest
                self.buckets.setdefault(key, deque()).append(now)
                self.buckets.move_to_end(key)
