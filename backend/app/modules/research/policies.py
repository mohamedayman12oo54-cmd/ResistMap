"""Case scope is ownership or current membership, independent of technical role."""
from sqlalchemy import and_, or_, select

from app.core.errors import ApiProblem, ErrorCode
from app.modules.research.models import CaseMember, ResearchCase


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
    if case["status"] != "draft":
        raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Case is read-only")
