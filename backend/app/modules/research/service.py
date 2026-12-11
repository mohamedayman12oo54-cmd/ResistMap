"""Case transactions and versioned writes under the account → release → case lock order."""
from uuid import uuid4

from sqlalchemy import func, insert, select, text, tuple_, update
from sqlalchemy.exc import IntegrityError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.evidence.fixtures import EvidenceError
from app.modules.evidence.models import SourceRecord
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.rights import lock_releases
from app.modules.operations.service import write_audit
from app.modules.research.models import CaseEvidence, ResearchCase
from app.modules.research.policies import require_writer, unavailable, visible_case, visible_cases
from app.modules.research.schemas import Attachment, AttachmentPage, Case, CasePage

ATTACH_COLUMNS = tuple(getattr(CaseEvidence, name) for name in Attachment.model_fields)
MAX_CASE_VERSION = 2_147_483_647


def case_dto(row):
    return Case(**{name: row[name] for name in Case.model_fields})


def list_cases(database, access, principal, limit, offset):
    with read_snapshot(database) as (tx, _):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        rows = tx.execute(
            visible_cases(principal).order_by(ResearchCase.updated_at.desc(), ResearchCase.id)
            .offset(offset).limit(limit + 1)
        ).mappings().all()
        return CasePage(items=[case_dto(row) for row in rows[:limit]], limit=limit, offset=offset,
                        has_more=len(rows) > limit)


def case_detail(database, access, principal, case_id):
    with read_snapshot(database) as (tx, _):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        return case_dto(visible_case(tx, principal, case_id))


def create_case(database, access, principal, payload, request_id):
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        result = tx.execute(
            insert(ResearchCase).values(id=uuid4(), owner_id=principal.user_id, **payload.model_dump())
            .returning(*ResearchCase.__table__.columns)
        ).mappings().one()
        write_audit(tx, action="case_create", outcome="success", actor_id=principal.user_id,
                    resource_id=result["id"], request_id=request_id)
        return case_dto(result)


def list_attachments(database, access, principal, case_id, limit, offset):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        permitted = permitted_publications(tx, approved, case["purpose"], as_of, require_analyze=True)
        scope = [(release, run, kind) for release, (run, kind) in permitted.items()]
        rows = tx.execute(
            select(*ATTACH_COLUMNS)
            .join(SourceRecord, SourceRecord.id == CaseEvidence.source_record_id)
            .where(
                CaseEvidence.case_id == case_id, CaseEvidence.removed_at.is_(None),
                tuple_(SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind).in_(scope),
            ).order_by(CaseEvidence.added_at, CaseEvidence.id).offset(offset).limit(limit + 1)
        ).mappings().all()
        return AttachmentPage(items=[Attachment(**row) for row in rows[:limit]], limit=limit, offset=offset,
                              has_more=len(rows) > limit)


def _duplicate():
    return ApiProblem(409, ErrorCode.STATE_CONFLICT, "Evidence is already attached")


def attach(database, access, principal, case_id, record_id, expected, request_id):
    approved = approved_catalog()
    try:
        with database.transaction() as tx:
            tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
            _, principal = access.verify_for_write(tx, principal)
            require_role(principal, "admin", "researcher")
            require_writer(visible_case(tx, principal, case_id), principal)
            release = tx.scalar(select(SourceRecord.release_id).where(SourceRecord.id == record_id))
            if release is None:
                raise unavailable()
            try:
                lock_releases(tx, release)
            except EvidenceError as error:
                if error.code != "RIGHTS_DENIED":
                    raise
                raise unavailable() from None

            locked = tx.scalar(select(ResearchCase.id).where(ResearchCase.id == case_id).with_for_update())
            if locked is None:
                raise unavailable()
            # These are separate READ COMMITTED statements after any lock wait.
            _, principal = access.revalidate_principal(tx, principal)
            require_role(principal, "admin", "researcher")
            case = visible_case(tx, principal, case_id)
            require_writer(case, principal)
            as_of = tx.scalar(select(func.clock_timestamp()))
            permitted = permitted_publications(
                tx, approved, case["purpose"], as_of, require_analyze=True, release_ids=(release,),
            )
            if release not in permitted:
                raise unavailable()
            run, kind = permitted[release]
            if tx.scalar(select(SourceRecord.id).where(
                SourceRecord.id == record_id, SourceRecord.release_id == release,
                SourceRecord.import_run_id == run, SourceRecord.record_kind == kind,
            )) is None:
                raise unavailable()
            # Compare canonical digits directly, even for an enormous input header.
            if expected != str(case["version"]):
                raise ApiProblem(412, ErrorCode.VERSION_CONFLICT, "Case version has changed")
            if tx.scalar(select(CaseEvidence.id).where(
                CaseEvidence.case_id == case_id, CaseEvidence.source_record_id == record_id,
                CaseEvidence.removed_at.is_(None),
            )) is not None:
                raise _duplicate()
            if case["version"] == MAX_CASE_VERSION:
                raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Case version cannot advance")
            attached = tx.execute(insert(CaseEvidence).values(
                id=uuid4(), case_id=case_id, source_record_id=record_id, added_by=principal.user_id,
            ).returning(*ATTACH_COLUMNS)).mappings().one()
            version = tx.scalar(update(ResearchCase).where(ResearchCase.id == case_id).values(
                version=ResearchCase.version + 1, updated_at=func.clock_timestamp(),
            ).returning(ResearchCase.version))
            write_audit(tx, action="case_attach", outcome="success", actor_id=principal.user_id,
                        resource_id=attached["id"], request_id=request_id)
            return Attachment(**attached), version
    except IntegrityError as error:
        if (getattr(error.orig, "sqlstate", None) == "23505"
                and error.orig.diag.constraint_name == "uq_case_evidence_active"):
            raise _duplicate() from None
        raise
