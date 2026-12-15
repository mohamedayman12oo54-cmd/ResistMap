from app.core.errors import ApiProblem
from app.modules.operations.service import audit_denial

AUDIT_ATTEMPTS_PER_ACTION = 20
REJECTION_ACTIONS = frozenset({
    "login", "logout", "infer_disabled", "prediction_create", "case_create", "case_attach", "case_update", "identity_investigate",
    "member_set", "member_revoke", "case_detach",
    "review_note_create", "dispute_create",
    "report_create", "disclosure_assess",
})


def audit_rejected_write(request, *, action, outcome="denied"):
    if action not in REJECTION_ACTIONS:
        raise ValueError("Unknown rejection audit action")
    state = request.app.state
    try:
        # Only fixed, allowlisted route actions reach this separate write
        # budget. Admission here never changes the original HTTP rejection.
        state.rejection_audit_limiter.check(("audit", action, AUDIT_ATTEMPTS_PER_ACTION))
    except ApiProblem:
        return
    audit_denial(state.database, action=action, request_id=request.state.request_id, outcome=outcome)
