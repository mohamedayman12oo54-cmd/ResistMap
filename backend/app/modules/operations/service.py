import json
from uuid import UUID, uuid4

from sqlalchemy import bindparam, text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import DatabaseTargetError, REVISION
from app.core.logging import logger
from app.modules.evidence.models import EVIDENCE_TABLES
from app.modules.ml.models import ML_TABLES
from app.modules.identity.models import IDENTITY_TABLES
from app.modules.operations.queries import AUDIT_PAGE
from app.modules.operations.schemas import Audit, AuditPage, Capabilities
from app.modules.output.models import OUTPUT_TABLES
from app.modules.research.models import RESEARCH_TABLES
from app.modules.review.models import REVIEW_TABLES

CORE_COLUMNS = {
    "users": {"id", "username", "password_hash", "role", "is_active", "created_at"},
    "sessions": {"id", "user_id", "token_hash", "created_at", "expires_at", "revoked_at"},
    "audit_events": {
        "id", "actor_id", "action", "resource_type", "resource_id",
        "outcome", "request_id", "metadata", "created_at",
    },
}
CORE_COLUMNS.update({
    entity.__tablename__: {column.name for column in entity.__table__.columns}
    for entity in (*EVIDENCE_TABLES, *RESEARCH_TABLES, *IDENTITY_TABLES, *REVIEW_TABLES, *OUTPUT_TABLES, *ML_TABLES)
})
CATALOG_COLUMNS = text(
    "SELECT cols.table_name, cols.column_name FROM information_schema.columns cols "
    "JOIN information_schema.tables tbl USING (table_catalog, table_schema, table_name) "
    "WHERE cols.table_schema = 'public' AND tbl.table_type = 'BASE TABLE' "
    "AND cols.table_name IN :names"
).bindparams(bindparam("names", expanding=True))
MEMBER_CHANGES = {"member_add", "member_change", "member_reactivate", "member_revoke"}
AUDIT_RESOURCES = {
    **dict.fromkeys(MEMBER_CHANGES, "case"),
    "member_set": "case",
    "case_detach": "attachment",
    "foundation_verify": "foundation",
    "login": "session",
    "logout": "session",
    "infer_disabled": "capability",
    "prediction_create": "prediction",
    "account_provision": "account",
    "account_reset": "account",
    "account_deactivate": "account",
    "account_role": "account",
    "evidence_register": "evidence",
    "evidence_rights": "evidence",
    "case_create": "case",
    "case_attach": "attachment",
    "case_update": "case",
    "identity_investigate": "investigation",
    "review_note_create": "note",
    "dispute_create": "dispute",
    "report_create": "report",
    "disclosure_assess": "disclosure_decision",
}


def capability_state(ml="disabled"):
    return Capabilities(
        data_mode="synthetic_only", genomic="unavailable", surveillance="out_of_scope",
        ml=ml, external_disclosure="disabled", contract_version="0.5.0",
    )


def core_ready(database):
    try:
        with database.transaction() as session:
            revisions = session.execute(text("SELECT version_num FROM public.alembic_version")).scalars().all()
            if revisions != [REVISION]:
                return False
            columns = session.execute(CATALOG_COLUMNS, {"names": tuple(CORE_COLUMNS)}).all()
            return set(columns) == {
                (table, column) for table, names in CORE_COLUMNS.items() for column in names
            }
    except (SQLAlchemyError, DatabaseTargetError):
        return False


def write_audit(session, *, action, outcome, actor_id=None, resource_id=None, request_id=None,
                member_id=None, member_level=None):
    # Deliberately no arbitrary metadata. Add reviewed action codes and DTOs with their use cases.
    if action not in AUDIT_RESOURCES or outcome not in {"success", "denied", "failed"}:
        raise ValueError("Unknown audit action or outcome")
    metadata = {}
    if action in MEMBER_CHANGES and outcome == "success":
        if member_level not in {"viewer", "contributor"}:
            raise ValueError("Invalid membership audit level")
        metadata = {"user_id": str(UUID(str(member_id))), "access_level": member_level}
    session.execute(text(
        "INSERT INTO public.audit_events "
        "(id, actor_id, action, resource_type, resource_id, outcome, request_id, metadata) "
        "VALUES (:id, :actor, :action, :resource_type, :resource, :outcome, :request, CAST(:metadata AS jsonb))"
    ), {
        "metadata": json.dumps(metadata),
        "id": uuid4(), "action": action, "outcome": outcome, "resource_type": AUDIT_RESOURCES[action],
        "actor": UUID(str(actor_id)) if actor_id is not None else None,
        "resource": str(UUID(str(resource_id))) if resource_id is not None else None,
        "request": str(UUID(str(request_id))) if request_id is not None else None,
    })


def audit_denial(database, *, action, request_id=None, outcome="denied"):
    if outcome not in {"denied", "failed"}:
        raise ValueError("Invalid best-effort audit outcome")
    correlation = None
    try:
        correlation = str(UUID(str(request_id))) if request_id is not None else None
        with database.transaction() as session:
            write_audit(session, action=action, outcome=outcome, request_id=correlation)
    except (SQLAlchemyError, DatabaseTargetError, ValueError):
        logger.warning("%s", json.dumps({
            "event": "denial_audit_unavailable", "request_id": correlation,
        }, separators=(",", ":")))


def audit_page(tx, limit, offset):
    rows = tx.execute(AUDIT_PAGE, {"page_size": limit, "start_at": offset}).all()
    # Technical administration alone does not authorize the referenced resource.
    items = [
        Audit(id=row.id, actor_id=row.actor_id, action=row.action, resource_type=row.resource_type,
              resource_id=None, outcome=row.outcome, request_id=row.request_id, created_at=row.created_at)
        for row in rows[:limit]
    ]
    return AuditPage(items=items, limit=limit, offset=offset, has_more=len(rows) > limit)
