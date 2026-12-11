"""Creator-scoped exact-link metadata for the internal reference closure."""
from sqlalchemy import cast, func, select, tuple_
from sqlalchemy.dialects.postgresql import ARRAY, array
from sqlalchemy.orm import aliased

from app.modules.evidence.models import IdentifierClaim, SourceRecord
from app.modules.identity.models import IdentityInvestigation as Investigation, IdentityLink as Link
from app.modules.identity.service import MATCH_REASON, METHOD, VERSION


def link_reference_metadata(author, publications, attached_sources):
    left_claim, right_claim = aliased(IdentifierClaim), aliased(IdentifierClaim)
    anchor, candidate = aliased(SourceRecord), aliased(SourceRecord)
    allowed = [(release, run, kind) for release, (run, kind) in publications.items()]
    releases = cast(array(list(publications)), ARRAY(SourceRecord.release_id.type))
    return (
        select(Link.id, Link.supersedes_id, Link.investigation_id, Link.left_claim_id, Link.right_claim_id,
               anchor.id.label("anchor_id"), candidate.id.label("candidate_id"),
               Investigation.scope_snapshot_ids)
        .select_from(Link)
        .join(Investigation, Investigation.id == Link.investigation_id)
        .join(left_claim, left_claim.id == Link.left_claim_id)
        .join(right_claim, right_claim.id == Link.right_claim_id)
        .join(anchor, anchor.id == left_claim.source_record_id)
        .join(candidate, candidate.id == right_claim.source_record_id)
        .where(
            Investigation.created_by == author,
            Investigation.method == METHOD, Investigation.method_version == VERSION,
            Investigation.outcome.in_(("ambiguous", "candidates_found")),
            Investigation.anchor_record_id == anchor.id,
            Investigation.scope_snapshot_ids.contained_by(releases),
            Investigation.scope_snapshot_ids.any(candidate.release_id),
            anchor.id.in_(attached_sources), candidate.id.in_(attached_sources), anchor.id != candidate.id,
            tuple_(anchor.release_id, anchor.import_run_id, anchor.record_kind).in_(allowed),
            tuple_(candidate.release_id, candidate.import_run_id, candidate.record_kind).in_(allowed),
            left_claim.namespace.collate("C") == right_claim.namespace.collate("C"),
            left_claim.raw_value.collate("C") == right_claim.raw_value.collate("C"),
            left_claim.raw_value.collate("C").not_in(("", "NA")),
            Link.status.in_(("suggested", "disputed")), Link.authority_ref.is_(None),
            Link.basis == func.jsonb_build_object(
                "reason", cast(MATCH_REASON, SourceRecord.record_kind.type),
                "supporting_record_ids", func.jsonb_build_array(candidate.id),
                "contradicting_record_ids", func.jsonb_build_array(),
            ),
        )
    )
