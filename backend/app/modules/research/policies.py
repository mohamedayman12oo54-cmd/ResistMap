"""Case scope is ownership or current membership, independent of technical role."""
from sqlalchemy import and_, or_, select

from app.core.errors import ApiProblem, ErrorCode
from app.modules.evidence.fixtures import PURPOSE
from app.modules.research.models import CaseMember, ResearchCase

MAX_CASE_VERSION = 2_147_483_647


def unavailable():
    return ApiProblem(404, ErrorCode.NOT_FOUND, "Resource unavailable")


def visible_cases(principal):
    return (
        select(*ResearchCase.__table__.columns, CaseMember.access_level)
        .outerjoin(CaseMember, and_(
            CaseMember.case_id == ResearchCase.id,
            CaseMember.user_id == principal.user_id,
            CaseMember.revoked_at.is_(None),
        ))
        .where(or_(ResearchCase.owner_id == principal.user_id, CaseMember.user_id.is_not(None)))
    )


def visible_case(tx, principal, case_id):
    row = tx.execute(visible_cases(principal).where(ResearchCase.id == case_id)).mappings().one_or_none()
    if row is None:
        raise unavailable()
    return row


def require_writer(case, principal):
    if case["owner_id"] != principal.user_id and case["access_level"] != "contributor":
        raise ApiProblem(403, ErrorCode.FORBIDDEN, "Case write not allowed")
    require_draft(case)


def require_owner(case, principal):
    if case["owner_id"] != principal.user_id:
        raise ApiProblem(403, ErrorCode.FORBIDDEN, "Case write not allowed")


def require_draft(case):
    """Shared terminal-state guard for case mutation services under the case lock."""
    if case["status"] != "draft":
        raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Case is read-only")


def require_version(case, expected):
    # Compare canonical digits directly, even for arbitrarily long headers.
    if expected != str(case["version"]):
        raise ApiProblem(412, ErrorCode.VERSION_CONFLICT, "Case version has changed")


def require_version_capacity(case):
    if case["version"] == MAX_CASE_VERSION:
        raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Case version cannot advance")


def eligibility_block(status, purpose, capabilities):
    if status != "draft":
        return "CASE_ARCHIVED"
    if purpose != PURPOSE:
        return "PURPOSE_NOT_SUPPORTED"
    if capabilities.data_mode != "synthetic_only":
        return "DEMO_PROFILE_UNAVAILABLE"
    return None
