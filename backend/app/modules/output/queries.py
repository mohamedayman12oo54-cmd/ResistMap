"""Bounded reference-only queries and complete manifest authorization."""
from collections import defaultdict
from dataclasses import dataclass

from sqlalchemy import select

from app.core.errors import ApiProblem, ErrorCode
from app.modules.evidence.service import correction_reference_metadata
from app.modules.identity.references import link_reference_metadata
from app.modules.output.codec import reference_metadata
from app.modules.output.models import ResearchReport
from app.modules.output.schemas import REFERENCE_KEYS, REFERENCE_LIMIT, REPORT_SCAN_LIMIT
from app.modules.research.policies import unavailable
from app.modules.research.queries import report_attachments
from app.modules.review.queries import (
    authorized_disputes, authorized_note_metadata, dispute_reference_metadata, note_reference_metadata,
)

EDGE_BUDGET = 32768


def scope_too_broad():
    return ApiProblem(422, ErrorCode.SCOPE_TOO_BROAD, "Report scope exceeds the local limit")


def bounded(tx, statement, limit):
    rows = tx.execute(statement.limit(limit + 1)).all()
    if len(rows) > limit:
        raise scope_too_broad()
    return rows


def _selected(statement, ids):
    return statement if ids is None else statement.where(statement.selected_columns.id.in_(ids))


def _group(tx, statement):
    by_parent = defaultdict(set)
    for parent, child in bounded(tx, statement, EDGE_BUDGET):
        by_parent[parent].add(child)
    return by_parent


@dataclass
class Catalog:
    attachments: dict
    notes: dict
    note_evidence: dict
    disputes: dict
    identity: dict
    corrections: dict

    def source_and_release_ids(self, attachment_ids, identity_ids, correction_ids):
        sources, releases = set(), set()
        for key in attachment_ids:
            row = self.attachments[key]
            sources.add(row.source_record_id)
            releases.add(row.release_id)
        for key in identity_ids:
            releases.update(self.identity[key].scope_snapshot_ids)
        for key in correction_ids:
            row = self.corrections[key]
            sources.update((row.old_record_id, row.new_record_id))
            releases.update((row.old_release_id, row.new_release_id))
        return sources, releases

    def manifest(self):
        sources, releases = self.source_and_release_ids(self.attachments, self.identity, self.corrections)
        refs = dict(zip(REFERENCE_KEYS, (
            self.attachments, sources, releases, self.notes, self.disputes, self.identity, self.corrections,
        ), strict=True))
        if sum(map(len, refs.values())) > REFERENCE_LIMIT:
            raise scope_too_broad()
        return {key: sorted(ids) for key, ids in refs.items()}

    def authorizes(self, refs):
        attachments, notes, disputes, identities, corrections = (
            set(refs.attachment_ids), set(refs.note_ids), set(refs.dispute_ids),
            set(refs.identity_link_ids), set(refs.correction_ids),
        )
        if not (
            attachments <= self.attachments.keys() and notes <= self.notes.keys()
            and disputes <= self.disputes.keys() and identities <= self.identity.keys()
            and corrections <= self.corrections.keys()
        ):
            return False
        if any((self.notes[key] is not None and self.notes[key] not in notes)
               or not self.note_evidence.get(key, set()) <= attachments for key in notes):
            return False
        if any(len(self.disputes[key]) < 2 or not self.disputes[key] <= notes for key in disputes):
            return False
        attached_sources = {self.attachments[key].source_record_id for key in attachments}
        for key in identities:
            row = self.identity[key]
            if {row.anchor_id, row.candidate_id} - attached_sources:
                return False
            if row.supersedes_id is not None:
                if row.supersedes_id not in identities:
                    return False
                previous = self.identity[row.supersedes_id]
                if (previous.investigation_id, previous.left_claim_id, previous.right_claim_id) != (
                    row.investigation_id, row.left_claim_id, row.right_claim_id,
                ):
                    return False
        if any(not {self.corrections[key].old_record_id, self.corrections[key].new_record_id} & attached_sources
               for key in corrections):
            return False
        sources, releases = self.source_and_release_ids(attachments, identities, corrections)
        return sources == set(refs.source_record_ids) and releases == set(refs.release_ids)


def catalog_for(tx, case_id, principal, permitted, references=None):
    """Batch only immutable relationship metadata for creation or a bounded report set."""
    capturing = references is None
    limit = REFERENCE_LIMIT if capturing else REPORT_SCAN_LIMIT * REFERENCE_LIMIT
    ids = (
        dict.fromkeys(REFERENCE_KEYS)
        if capturing else {key: {item for ref in references for item in getattr(ref, key)} for key in REFERENCE_KEYS}
    )

    note_stmt = _selected(authorized_note_metadata(case_id, permitted), ids["note_ids"])
    notes = dict(bounded(tx, note_stmt, limit))
    note_evidence = _group(tx, note_reference_metadata(case_id, notes))
    dispute_scope = authorized_disputes(case_id, permitted)
    dispute_stmt = _selected(dispute_scope.with_only_columns(dispute_scope.selected_columns.id), ids["dispute_ids"])
    scoped_disputes = [row.id for row in bounded(tx, dispute_stmt, limit)]
    dispute_refs = _group(tx, dispute_reference_metadata(case_id, scoped_disputes))

    attachments = {}
    if capturing:
        attachments = {row.id: row for row in bounded(tx, report_attachments(case_id, permitted, active=True), limit)}
        ids["attachment_ids"] = {key for group in note_evidence.values() for key in group} - attachments.keys()
    attached = _selected(report_attachments(case_id, permitted), ids["attachment_ids"])
    attachments.update((row.id, row) for row in bounded(tx, attached, limit))
    source_ids = {row.source_record_id for row in attachments.values()}
    links = _selected(link_reference_metadata(principal.user_id, permitted, source_ids), ids["identity_link_ids"])
    candidates = _selected(correction_reference_metadata(permitted, source_ids), ids["correction_ids"])
    identity = {row.id: row for row in bounded(tx, links, limit)}
    corrections = {row.id: row for row in bounded(tx, candidates, limit)}
    return Catalog(attachments, notes, note_evidence, dispute_refs, identity, corrections)


def report_reference_rows(tx, case_id, report_id=None):
    stmt = select(
        ResearchReport.id, ResearchReport.schema_version, ResearchReport.snapshot.delete_path(["limitations"]),
    ).where(ResearchReport.case_id == case_id)
    if report_id is not None:
        stmt = stmt.where(ResearchReport.id == report_id)
    return {
        key: reference_metadata(version, value)
        for key, version, value in bounded(tx, stmt, 1 if report_id is not None else REPORT_SCAN_LIMIT)
    }


def report_rows(tx, case_id, authorized_ids, limit, offset=0):
    return tx.execute(
        select(*ResearchReport.__table__.columns)
        .where(ResearchReport.case_id == case_id, ResearchReport.id.in_(authorized_ids))
        .order_by(ResearchReport.created_at.desc(), ResearchReport.id).offset(offset).limit(limit + 1)
    ).mappings().all()


def authorized_report_rows(tx, case_id, principal, permitted, limit, offset=0, *, report_id=None):
    candidates = report_reference_rows(tx, case_id, report_id)
    if candidates:
        scope = catalog_for(tx, case_id, principal, permitted, list(candidates.values()))
        allowed_ids = [key for key, refs in candidates.items() if scope.authorizes(refs)]
        rows = report_rows(tx, case_id, allowed_ids, limit, offset)
        if rows:
            anchors = {
                row["id"]: {scope.attachments[key].source_record_id for key in candidates[row["id"]].attachment_ids}
                for row in rows[:limit]
            }
            return rows, anchors
    if report_id is not None:
        raise unavailable()
    return [], {}


def correction_impacts(tx, permitted, anchors):
    sources = set().union(*anchors.values())
    impacts = defaultdict(set)
    if sources:
        for row in bounded(tx, correction_reference_metadata(permitted, sources), EDGE_BUDGET):
            impacts[row.old_record_id].add(row.id)
            impacts[row.new_record_id].add(row.id)
    return impacts
