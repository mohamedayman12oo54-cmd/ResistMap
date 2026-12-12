"""Case transactions and versioned writes under the account → release → case lock order."""
from uuid import uuid4

from sqlalchemy import func, insert, select, text, update
from sqlalchemy.exc import IntegrityError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import active_user, lock_accounts, require_role
from app.modules.evidence.fixtures import EvidenceError
from app.modules.evidence.models import SourceRecord
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.rights import lock_releases
from app.modules.operations.service import capability_state, write_audit
from app.modules.research.models import CaseEvidence, CaseMember, ResearchCase
from app.modules.research.policies import (
    eligibility_block, require_draft, require_owner, require_version, require_version_capacity,
    require_writer, unavailable, visible_case, visible_cases,
)
from app.modules.research.queries import active_attachments, active_occurrence, memberships, permitted_attachments
from app.modules.research.schemas import Attachment, AttachmentPage, Case, CasePage, Eligibility, Member, MemberPage

ATTACH_COLUMNS = tuple(getattr(CaseEvidence, name) for name in Attachment.model_fields)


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
        rows = tx.execute(
            permitted_attachments(case_id, permitted, *ATTACH_COLUMNS)
            .order_by(CaseEvidence.added_at, CaseEvidence.id).offset(offset).limit(limit + 1)
        ).mappings().all()
        return AttachmentPage(items=[Attachment(**row) for row in rows[:limit]], limit=limit, offset=offset,
                              has_more=len(rows) > limit)


def update_case(database, access, principal, case_id, payload, expected, request_id):
    approved = approved_catalog()
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        preliminary = visible_case(tx, principal, case_id)
        require_owner(preliminary, principal)
        require_draft(preliminary)
        releases = set(tx.scalars(active_attachments(case_id, SourceRecord.release_id).distinct()))
        lock_case_releases(tx, *releases)
        case, principal = locked_case(tx, access, principal, case_id)
        require_owner(case, principal)
        refs = tx.execute(active_attachments(
            case_id, SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind,
        ).distinct()).all()
        if {ref.release_id for ref in refs} != releases:
            raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Case state has changed")
        if refs:
            as_of = tx.scalar(select(func.clock_timestamp()))
            permitted = permitted_publications(
                tx, approved, case["purpose"], as_of, require_analyze=True, release_ids=tuple(sorted(releases)),
            )
            if any(permitted.get(release) != (run, kind) for release, run, kind in refs):
                raise unavailable()
        require_draft(case)
        require_version(case, expected)
        require_version_capacity(case)
        result = tx.execute(
            update(ResearchCase).where(ResearchCase.id == case_id)
            .values(**payload.model_dump(exclude_unset=True),
                    version=ResearchCase.version + 1, updated_at=func.clock_timestamp())
            .returning(*ResearchCase.__table__.columns)
        ).mappings().one()
        write_audit(tx, action="case_update", outcome="success", actor_id=principal.user_id,
                    resource_id=case_id, request_id=request_id)
        return case_dto(result)


def eligibility(database, access, principal, case_id):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        reason = eligibility_block(case["status"], case["purpose"], capability_state())
        if reason is not None:
            status = "blocked"
        else:
            permitted = permitted_publications(tx, approved, case["purpose"], as_of, require_analyze=True)
            usable = bool(permitted) and tx.scalar(select(
                permitted_attachments(case_id, permitted, CaseEvidence.id).exists()
            ))
            status, reason = (
                ("eligible_for_demo", "DEMO_SCOPE_ONLY") if usable
                else ("unknown", "INSUFFICIENT_PERMITTED_EVIDENCE")
            )
        return Eligibility(
            status=status, reason_codes=[reason, "SCIENTIFIC_APPROVAL_NOT_ESTABLISHED"],
            case_version=case["version"], scientific_approval="not_established",
        )


def lock_case_releases(tx, *release_ids):
    try:
        lock_releases(tx, *release_ids)
    except EvidenceError as error:
        if error.code != "RIGHTS_DENIED":
            raise
        raise unavailable() from None


def locked_case(tx, access, principal, case_id):
    if tx.scalar(select(ResearchCase.id).where(ResearchCase.id == case_id).with_for_update()) is None:
        raise unavailable()
    # The following READ COMMITTED statements take fresh snapshots after waits.
    _, principal = access.revalidate_principal(tx, principal)
    require_role(principal, "admin", "researcher")
    return visible_case(tx, principal, case_id), principal


def _duplicate():
    return ApiProblem(409, ErrorCode.STATE_CONFLICT, "Evidence is already attached")


def advance_case_version(tx, case_id):
    """Advance an already locked draft case after the caller checks version and capacity."""
    return tx.scalar(update(ResearchCase).where(ResearchCase.id == case_id).values(
        version=ResearchCase.version + 1, updated_at=func.clock_timestamp(),
    ).returning(ResearchCase.version))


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
            lock_case_releases(tx, release)
            case, principal = locked_case(tx, access, principal, case_id)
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
            require_version(case, expected)
            if tx.scalar(select(CaseEvidence.id).where(
                CaseEvidence.case_id == case_id, CaseEvidence.source_record_id == record_id,
                CaseEvidence.removed_at.is_(None),
            )) is not None:
                raise _duplicate()
            require_version_capacity(case)
            attached = tx.execute(insert(CaseEvidence).values(
                id=uuid4(), case_id=case_id, source_record_id=record_id, added_by=principal.user_id,
            ).returning(*ATTACH_COLUMNS)).mappings().one()
            version = advance_case_version(tx, case_id)
            write_audit(tx, action="case_attach", outcome="success", actor_id=principal.user_id,
                        resource_id=attached["id"], request_id=request_id)
            return Attachment(**attached), version
    except IntegrityError as error:
        if (getattr(error.orig, "sqlstate", None) == "23505"
                and error.orig.diag.constraint_name == "uq_case_evidence_active"):
            raise _duplicate() from None
        raise


def list_members(database, access, principal, case_id, limit, offset):
    with read_snapshot(database) as (tx, _):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        require_owner(case, principal)
        rows = tx.execute(
            memberships(case_id).where(CaseMember.user_id != case["owner_id"])
            .order_by(CaseMember.added_at, CaseMember.user_id).offset(offset).limit(limit + 1)
        ).mappings().all()
        return MemberPage(items=[Member(**row) for row in rows[:limit]], limit=limit,
                          offset=offset, has_more=len(rows) > limit)


def _owner_draft(case, principal):
    require_owner(case, principal)
    require_draft(case)


def change_member(database, access, principal, case_id, user_id, level, expected, request_id):
    """A null level requests revocation. Serialize both accounts before taking the case lock."""
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        lock_accounts(tx, principal.user_id, user_id)
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        _owner_draft(visible_case(tx, principal, case_id), principal)
        case, principal = locked_case(tx, access, principal, case_id)
        _owner_draft(case, principal)
        require_version(case, expected)
        if user_id == principal.user_id or not active_user(tx, user_id):
            raise unavailable()
        query = memberships(case_id).where(CaseMember.user_id == user_id)
        prior = tx.execute(query).mappings().one_or_none()
        if level is None:
            if prior is None:
                raise unavailable()
            if prior["revoked_at"] is not None:
                return None, case["version"]
            action = "member_revoke"
        else:
            if prior is None:
                action = "member_add"
            elif prior["revoked_at"] is not None:
                action = "member_reactivate"
            elif prior["access_level"] != level:
                action = "member_change"
            else:
                return Member(**prior), case["version"]

        require_version_capacity(case)
        if not tx.scalar(select(func.public.rm_change_member(case_id, principal.user_id, user_id, level))):
            raise unavailable()
        member = Member(**tx.execute(query).mappings().one())
        version = advance_case_version(tx, case_id)
        write_audit(tx, action=action, outcome="success", actor_id=principal.user_id,
                    resource_id=case_id, request_id=request_id, member_id=user_id, member_level=member.access_level)
        return member, version


def detach(database, access, principal, case_id, attachment_id, expected, request_id):
    approved = approved_catalog()
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        _owner_draft(visible_case(tx, principal, case_id), principal)
        release = tx.scalar(active_occurrence(case_id, attachment_id))
        if release is None:
            raise unavailable()
        lock_case_releases(tx, release)
        case, principal = locked_case(tx, access, principal, case_id)
        _owner_draft(case, principal)
        permitted = permitted_publications(
            tx, approved, case["purpose"], tx.scalar(select(func.clock_timestamp())),
            require_analyze=True, release_ids=(release,),
        )
        occurrence = permitted_attachments(case_id, permitted, CaseEvidence.id).where(
            CaseEvidence.id == attachment_id,
        )
        if tx.scalar(occurrence) is None:
            raise unavailable()
        require_version(case, expected)
        require_version_capacity(case)
        if not tx.scalar(select(func.public.rm_detach(case_id, principal.user_id, attachment_id))):
            raise unavailable()
        version = advance_case_version(tx, case_id)
        write_audit(tx, action="case_detach", outcome="success", actor_id=principal.user_id,
                    resource_id=attachment_id, request_id=request_id)
        return version
