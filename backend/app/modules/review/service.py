"""Snapshot comparison and attributed reviews within the accepted lock hierarchy."""
from contextlib import contextmanager
from uuid import uuid4

from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.service import selected_ast
from app.modules.operations.service import capability_state, write_audit
from app.modules.research.policies import (
    require_version, require_version_capacity, require_writer, unavailable, visible_case,
)
from app.modules.research.service import advance_case_version, lock_case_releases, locked_case
from app.modules.review.models import ReviewNote
from app.modules.review.queries import active_scope, note_dependencies, revision_dependencies, visible_disputes, visible_notes
from app.modules.review.schemas import COMPARISON_LIMIT, Comparison, Dispute, DisputePage, Note, NotePage

APPEND_NOTE = text("""
    SELECT public.rm_append_review_note(
        :id, :case_id, :author_id, :note_type, :body, :claimed_capacity,
        :comparability, :uncertainty, :supersedes_id, CAST(:case_evidence_ids AS uuid[])
    )
""")
APPEND_DISPUTE = text("""
    SELECT public.rm_append_dispute(:id, :case_id, :opened_by, :reason, CAST(:note_ids AS uuid[]))
""")


@contextmanager
def _case_snapshot(database, access, principal, case_id):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        permitted = permitted_publications(tx, approved, case["purpose"], as_of, require_analyze=True)
        yield tx, case, permitted


def _require_publications(permitted, references):
    if any(permitted.get(row.release_id) != (row.import_run_id, row.record_kind) for row in references):
        raise unavailable()


def comparison(database, access, principal, case_id, selection, read_predictions):
    with _case_snapshot(database, access, principal, case_id) as (tx, case, permitted):
        attachments = active_scope(tx, case_id, selection)
        _require_publications(permitted, attachments.values())
        ast_ids = [attachments[key].source_record_id for key in selection if attachments[key].record_kind == "ast"]
        ast = selected_ast(tx, ast_ids)
        notes, truncated = visible_notes(tx, case_id, permitted, COMPARISON_LIMIT, selected=selection)
        capabilities = capability_state()
        prediction_status, predictions, predictions_truncated = read_predictions(case_id, selection, capabilities)
        limitations = [
            "Engineering demo using synthetic source observations.",
            "Scientific comparability has not been established.",
            "Genomic findings are unavailable and prediction is disabled.",
        ]
        if len(ast) != len(selection):
            limitations.append("Genome metadata and crosswalk records have no AST comparison projection.")
        if not ast:
            limitations.append("No AST observations were selected.")
        return Comparison(
            case_id=case_id, case_version=case["version"], ast=ast, genomic_status=capabilities.genomic,
            prediction_status=prediction_status, predictions=predictions, comparability="not_determined",
            limitations=limitations, review_notes=notes, notes_truncated=truncated,
            predictions_truncated=predictions_truncated,
        )


def list_notes(database, access, principal, case_id, limit, offset):
    with _case_snapshot(database, access, principal, case_id) as (tx, _, permitted):
        items, has_more = visible_notes(tx, case_id, permitted, limit, offset)
        return NotePage(items=items, limit=limit, offset=offset, has_more=has_more)


def list_disputes(database, access, principal, case_id, limit, offset):
    with _case_snapshot(database, access, principal, case_id) as (tx, _, permitted):
        items, has_more = visible_disputes(tx, case_id, permitted, limit, offset)
        return DisputePage(items=items, limit=limit, offset=offset, has_more=has_more)


def _conflict():
    return ApiProblem(409, ErrorCode.STATE_CONFLICT, "Review state has changed")


def _write_dependencies(tx, case_id, payload):
    active = active_scope(tx, case_id, payload.case_evidence_ids)
    historical = revision_dependencies(tx, case_id, payload.supersedes_id)
    return [*active.values(), *historical]


def _check_predecessor(tx, case_id, author_id, payload):
    predecessor = payload.supersedes_id
    if predecessor is None:
        return
    parent = tx.execute(select(ReviewNote.author_id, ReviewNote.note_type).where(
        ReviewNote.case_id == case_id, ReviewNote.id == predecessor,
    )).one_or_none()
    if parent is None:
        raise unavailable()
    if parent.author_id != author_id:
        raise ApiProblem(403, ErrorCode.FORBIDDEN, "Review revision not allowed")
    if parent.note_type != payload.note_type or tx.scalar(select(select(ReviewNote.id).where(
        ReviewNote.case_id == case_id, ReviewNote.supersedes_id == predecessor,
    ).exists())):
        raise _conflict()


def create_note(database, access, principal, case_id, payload, expected, request_id):
    approved = approved_catalog()
    try:
        with database.transaction() as tx:
            tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
            _, principal = access.verify_for_write(tx, principal)
            require_role(principal, "admin", "researcher")
            require_writer(visible_case(tx, principal, case_id), principal)
            preliminary = _write_dependencies(tx, case_id, payload)
            releases = {row.release_id for row in preliminary}
            lock_case_releases(tx, *releases)
            case, principal = locked_case(tx, access, principal, case_id)
            require_writer(case, principal)
            try:
                dependencies = _write_dependencies(tx, case_id, payload)
            except ApiProblem as error:
                if error.code != ErrorCode.NOT_FOUND:
                    raise
                raise _conflict() from None
            if {row.release_id for row in dependencies} != releases:
                raise _conflict()
            if dependencies:
                permitted = permitted_publications(
                    tx, approved, case["purpose"], tx.scalar(select(func.clock_timestamp())),
                    require_analyze=True, release_ids=tuple(sorted(releases)),
                )
                _require_publications(permitted, dependencies)
            require_version(case, expected)
            require_version_capacity(case)
            _check_predecessor(tx, case_id, principal.user_id, payload)
            values = {
                **payload.model_dump(), "id": uuid4(), "case_id": case_id, "author_id": principal.user_id,
                "case_evidence_ids": sorted(payload.case_evidence_ids),
            }
            created_at = tx.scalar(APPEND_NOTE, values)
            version = advance_case_version(tx, case_id)
            write_audit(tx, action="review_note_create", outcome="success", actor_id=principal.user_id,
                        resource_id=values["id"], request_id=request_id)
            return Note(**values, created_at=created_at), version
    except IntegrityError as error:
        if (getattr(error.orig, "sqlstate", None) == "23505"
                and error.orig.diag.constraint_name == "uq_review_note_successor"):
            raise _conflict() from None
        raise


def create_dispute(database, access, principal, case_id, payload, expected, request_id):
    approved = approved_catalog()
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        require_writer(visible_case(tx, principal, case_id), principal)
        preliminary = note_dependencies(tx, case_id, payload.note_ids)
        releases = {row.release_id for row in preliminary}
        lock_case_releases(tx, *releases)
        case, principal = locked_case(tx, access, principal, case_id)
        require_writer(case, principal)
        dependencies = note_dependencies(tx, case_id, payload.note_ids)
        if {row.release_id for row in dependencies} != releases:
            raise _conflict()
        if dependencies:
            permitted = permitted_publications(
                tx, approved, case["purpose"], tx.scalar(select(func.clock_timestamp())),
                require_analyze=True, release_ids=tuple(sorted(releases)),
            )
            _require_publications(permitted, dependencies)
        require_version(case, expected)
        require_version_capacity(case)
        values = {
            "id": uuid4(), "case_id": case_id, "opened_by": principal.user_id,
            "reason": payload.reason, "note_ids": sorted(payload.note_ids),
        }
        stamp = tx.scalar(APPEND_DISPUTE, values)
        version = advance_case_version(tx, case_id)
        write_audit(tx, action="dispute_create", outcome="success", actor_id=principal.user_id,
                    resource_id=values["id"], request_id=request_id)
        return Dispute(**values, opened_at=stamp, status="open"), version
