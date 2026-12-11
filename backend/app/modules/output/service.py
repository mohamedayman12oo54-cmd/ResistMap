"""Immutable report capture and live denial-only disclosure assessment."""
from contextlib import contextmanager
from uuid import uuid4

from sqlalchemy import func, insert, select, text

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.evidence.fixtures import AUDIENCE, PURPOSE
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.operations.service import write_audit
from app.modules.output.codec import checked_snapshot, digest, invalid_snapshot
from app.modules.output.models import DisclosureDecision, ResearchReport
from app.modules.output.queries import authorized_report_rows, catalog_for, correction_impacts
from app.modules.output.schemas import POLICY_VERSION, SCHEMA_VERSION, Disclosure, Report, ReportPage, Snapshot
from app.modules.research.policies import require_draft, require_owner, require_version, require_writer, unavailable, visible_case
from app.modules.research.service import lock_case_releases, locked_case

LIMITATIONS = [
    "Engineering demo using authorized synthetic references only.",
    "The draft covers the authorized scope. Scientific comparability, approval, and disclosure authority are unestablished.",
]


def _conflict():
    return ApiProblem(409, ErrorCode.STATE_CONFLICT, "Report scope has changed")


@contextmanager
def _authorized_read(database, access, principal, case_id):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        permitted = permitted_publications(tx, approved, case["purpose"], as_of, require_analyze=True)
        yield tx, principal, case, permitted


def _dto(row, snapshot, *, stale):
    fields = {key: row[key] for key in Report.model_fields if key not in {"snapshot", "stale", "disclosure_status"}}
    return Report(**fields, snapshot=snapshot, stale=stale, disclosure_status="not_authorized")


def _read_reports(tx, case_id, principal, case, permitted, limit, offset=0, *, report_id=None):
    rows, anchors = authorized_report_rows(tx, case_id, principal, permitted, limit, offset, report_id=report_id)
    visible = rows[:limit]
    snapshots = [checked_snapshot(row) for row in visible]
    impacts = correction_impacts(tx, permitted, anchors)
    result = []
    for row, snapshot in zip(visible, snapshots, strict=True):
        changed = set().union(*(impacts[key] for key in anchors[row["id"]]))
        result.append(_dto(row, snapshot, stale=row["case_version"] != case["version"]
                           or bool(changed - set(snapshot.correction_ids))))
    return result, len(rows) > limit


def list_reports(database, access, principal, case_id, limit, offset):
    with _authorized_read(database, access, principal, case_id) as (tx, principal, case, permitted):
        result, has_more = _read_reports(tx, case_id, principal, case, permitted, limit, offset)
        return ReportPage(items=result, limit=limit, offset=offset, has_more=has_more)


def report_detail(database, access, principal, case_id, report_id):
    with _authorized_read(database, access, principal, case_id) as (tx, principal, case, permitted):
        result, _ = _read_reports(tx, case_id, principal, case, permitted, 1, report_id=report_id)
        return result[0]


def _locked_principal(tx, access, principal):
    tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
    _, principal = access.verify_for_write(tx, principal)
    require_role(principal, "admin", "researcher")
    return principal


def _publications(tx, approved, case, basis=None):
    return permitted_publications(
        tx, approved, case["purpose"], tx.scalar(select(func.clock_timestamp())),
        require_analyze=True, decision_ids=basis,
    )


def create_report(database, access, principal, case_id, expected, request_id):
    approved = approved_catalog()
    with database.transaction() as tx:
        principal = _locked_principal(tx, access, principal)
        case = visible_case(tx, principal, case_id)
        require_writer(case, principal)
        first = catalog_for(tx, case_id, principal, _publications(tx, approved, case)).manifest()
        releases = set(first["release_ids"])
        lock_case_releases(tx, *releases)
        case, principal = locked_case(tx, access, principal, case_id)
        require_writer(case, principal)
        permitted = _publications(tx, approved, case)
        if releases - permitted.keys():
            raise unavailable()
        scope = catalog_for(tx, case_id, principal, permitted)
        refs = scope.manifest()
        if set(refs["release_ids"]) - releases:
            raise _conflict()
        require_version(case, expected)
        snapshot = Snapshot(**refs, limitations=LIMITATIONS)
        if not scope.authorizes(snapshot):
            raise invalid_snapshot()
        values = {
            "id": uuid4(), "case_id": case_id, "created_by": principal.user_id, "case_version": case["version"],
            "snapshot": snapshot.model_dump(mode="json"), "snapshot_sha256": digest(snapshot),
            "schema_version": SCHEMA_VERSION,
        }
        stamp = tx.scalar(insert(ResearchReport).values(**values).returning(ResearchReport.created_at))
        write_audit(tx, action="report_create", outcome="success", actor_id=principal.user_id,
                    resource_id=values["id"], request_id=request_id)
        return _dto({**values, "created_at": stamp}, snapshot, stale=False)


def _assessment_snapshot(tx, case_id, principal, permitted, report_id):
    rows, _ = authorized_report_rows(tx, case_id, principal, permitted, 1, report_id=report_id)
    return checked_snapshot(rows[0])


def assess(database, access, principal, case_id, report_id, payload, request_id):
    approved = approved_catalog()
    with database.transaction() as tx:
        principal = _locked_principal(tx, access, principal)
        case = visible_case(tx, principal, case_id)
        require_owner(case, principal)
        preliminary = _assessment_snapshot(tx, case_id, principal, _publications(tx, approved, case), report_id)
        require_draft(case)
        releases = set(preliminary.release_ids)
        lock_case_releases(tx, *releases)
        case, principal = locked_case(tx, access, principal, case_id)
        require_owner(case, principal)
        require_draft(case)
        basis = {}
        permitted = _publications(tx, approved, case, basis)
        snapshot = _assessment_snapshot(tx, case_id, principal, permitted, report_id)
        if snapshot != preliminary:
            raise _conflict()
        reasons = ["EXTERNAL_DISCLOSURE_DISABLED", "EXPORT_NOT_AUTHORIZED"]
        if payload.purpose != PURPOSE:
            reasons.append("PURPOSE_NOT_SUPPORTED")
        if payload.audience != AUDIENCE:
            reasons.append("AUDIENCE_NOT_AUTHORIZED")
        values = {
            **payload.model_dump(), "id": uuid4(), "report_id": report_id,
            "status": "denied", "reason_codes": reasons, "policy_version": POLICY_VERSION,
        }
        rights = sorted({str(decision) for release in releases for decision in basis[release]})
        stamp = tx.scalar(insert(DisclosureDecision).values(
            **values, requested_by=principal.user_id, basis_refs={"usage_decision_ids": rights, "authority_refs": []},
        ).returning(DisclosureDecision.created_at))
        write_audit(tx, action="disclosure_assess", outcome="success", actor_id=principal.user_id,
                    resource_id=values["id"], request_id=request_id)
        return Disclosure(**values, created_at=stamp)
