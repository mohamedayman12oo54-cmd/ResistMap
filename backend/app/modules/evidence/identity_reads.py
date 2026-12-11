"""Narrow evidence reads for diagnostics after the caller authorizes releases."""
from sqlalchemy import select, tuple_
from sqlalchemy.orm import aliased

from app.modules.evidence.models import IdentifierClaim, SourceRecord


def anchor_release(tx, record_id):
    return tx.scalar(select(SourceRecord.release_id).where(SourceRecord.id == record_id))


def _publication_scope(publications):
    return tuple_(SourceRecord.release_id, SourceRecord.import_run_id, SourceRecord.record_kind).in_(
        [(release, run, kind) for release, (run, kind) in publications.items()]
    )


def published_anchor(tx, record_id, publications):
    return tx.scalar(select(SourceRecord.id).where(
        SourceRecord.id == record_id, _publication_scope(publications),
    ))


def has_usable_claim(tx, anchor_id):
    return tx.scalar(select(IdentifierClaim.id).where(
        IdentifierClaim.source_record_id == anchor_id,
        IdentifierClaim.raw_value.collate("C").not_in(("", "NA")),
    ).limit(1)) is not None


def exact_pairs(tx, anchor_id, destinations, limit):
    left, right = aliased(IdentifierClaim, name="anchor_claim"), aliased(IdentifierClaim, name="candidate_claim")
    return tx.execute(
        select(left.id, right.id, right.source_record_id)
        .select_from(left)
        .join(right, (left.namespace.collate("C") == right.namespace.collate("C"))
              & (left.raw_value.collate("C") == right.raw_value.collate("C")))
        .join(SourceRecord, SourceRecord.id == right.source_record_id)
        .where(
            left.source_record_id == anchor_id, right.source_record_id != anchor_id,
            left.raw_value.collate("C").not_in(("", "NA")), _publication_scope(destinations),
        ).order_by(left.id, right.id).limit(limit)
    ).all()


def permitted_claim_records(tx, claim_ids, publications):
    return dict(tx.execute(
        select(IdentifierClaim.id, IdentifierClaim.source_record_id)
        .join(SourceRecord, SourceRecord.id == IdentifierClaim.source_record_id)
        .where(IdentifierClaim.id.in_(claim_ids), _publication_scope(publications))
    ).all())
