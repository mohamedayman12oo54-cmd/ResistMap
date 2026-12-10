from datetime import UTC, datetime
import json
import logging

logger = logging.getLogger("resistmap")
SAFE_METHODS = frozenset({"GET", "POST", "PATCH", "PUT", "DELETE", "HEAD", "OPTIONS"})
SAFE_ROUTES = frozenset({"/api/v1/health/live", "/api/v1/health/ready"})


def request_event(request_id, scope, status, started, elapsed_ms):
    if not started:
        return
    route = getattr(scope.get("route"), "path", "")
    method = scope.get("method")
    logger.info("%s", json.dumps({
        "event": "http_request", "timestamp": datetime.now(UTC).isoformat(),
        "request_id": request_id, "route": route if route in SAFE_ROUTES else "unmatched",
        "method": method if method in SAFE_METHODS else "OTHER",
        "status": status, "elapsed_ms": elapsed_ms,
    }, separators=(",", ":")))
