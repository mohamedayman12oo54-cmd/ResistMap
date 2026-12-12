from datetime import UTC, datetime
import json
import logging

from app.core.errors import ErrorCode

logger = logging.getLogger("resistmap")
SAFE_METHODS = frozenset({"GET", "POST", "PATCH", "PUT", "DELETE", "HEAD", "OPTIONS"})
SAFE_ROUTES = frozenset({
    "/api/v1/health/live", "/api/v1/health/ready", "/api/v1/auth/login",
    "/api/v1/auth/me", "/api/v1/auth/logout", "/api/v1/capabilities",
    "/api/v1/audit-events", "/api/v1/models", "/api/v1/cases/{case_id}/predictions",
    "/api/v1/sources", "/api/v1/releases", "/api/v1/records",
    "/api/v1/records/{record_id}", "/api/v1/ast-observations",
    "/api/v1/cases", "/api/v1/cases/{case_id}", "/api/v1/cases/{case_id}/evidence",
    "/api/v1/cases/{case_id}/eligibility", "/api/v1/cases/{case_id}/evidence/{attachment_id}",
    "/api/v1/cases/{case_id}/members", "/api/v1/cases/{case_id}/members/{user_id}",
    "/api/v1/cases/{case_id}/comparison", "/api/v1/cases/{case_id}/notes",
    "/api/v1/cases/{case_id}/disputes",
    "/api/v1/cases/{case_id}/reports", "/api/v1/cases/{case_id}/reports/{report_id}",
    "/api/v1/cases/{case_id}/reports/{report_id}/disclosure-assessments",
    "/api/v1/analytics/overview", "/api/v1/identifiers",
    "/api/v1/analytics/ast-distribution", "/api/v1/analytics/quality-distribution",
    "/api/v1/genomes", "/api/v1/identity-investigations", "/api/v1/identity-investigations/{investigation_id}",
})


def request_event(request_id, scope, status, started, elapsed_ms):
    if not started:
        return
    state = scope.get("state", {})
    route = state.get("route_template", getattr(scope.get("route"), "path", ""))
    method = scope.get("method")
    fields = {
        "event": "http_request", "timestamp": datetime.now(UTC).isoformat(),
        "request_id": request_id, "route": route if route in SAFE_ROUTES else "unmatched",
        "method": method if method in SAFE_METHODS else "OTHER",
        "status": status, "elapsed_ms": elapsed_ms,
    }
    error_code = state.get("safe_error_code")
    if isinstance(error_code, ErrorCode):
        fields["error_code"] = error_code.value
    logger.info("%s", json.dumps(fields, separators=(",", ":")))
