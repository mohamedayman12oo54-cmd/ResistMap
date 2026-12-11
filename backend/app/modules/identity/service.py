"""Exact-text diagnostics over explicitly authorized source occurrences."""
from uuid import uuid4

from sqlalchemy import func, insert, select, text

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.evidence.fixtures import EvidenceError
from app.modules.evidence.identity_reads import (
    anchor_release, exact_pairs, has_usable_claim, permitted_claim_records, published_anchor,
)
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.rights import lock_releases
from app.modules.identity.models import IdentityInvestigation, IdentityLink
from app.modules.identity.schemas import Investigation, Link, LinkBasis
from app.modules.operations.service import write_audit

METHOD = "exact_text"
VERSION = "1.0.0"
CAP = 200
MATCH_REASON = "Exact text in the same reported namespace"
REASONS = {
    "not_checked": "Anchor has no usable reported identifier claims",
    "no_match_in_scope": "No exact candidates in the inspected scope",
    "candidates_found": "Exact-text candidates on one source occurrence",
    "ambiguous": "Exact-text candidates on multiple source occurrences",
    "unavailable": "Diagnostic unavailable",
}
INV_COLUMNS = tuple(getattr(IdentityInvestigation, name) for name in Investigation.model_fields if name != "links")
LINK_COLUMNS = tuple(getattr(IdentityLink, name) for name in Link.model_fields)


def hidden():
    return ApiProblem(404, ErrorCode.NOT_FOUND, "Resource unavailable")


def invalid_history():
    return ApiProblem(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure")


def _scope(tx, approved, anchor_id, expected_release, scope_ids, purpose, as_of):
    relevant = set(scope_ids) | {expected_release}
    publications = permitted_publications(
        tx, approved, purpose, as_of, require_analyze=True, release_ids=tuple(sorted(relevant)),
    )
    if set(publications) != relevant or published_anchor(
        tx, anchor_id, {expected_release: publications[expected_release]},
    ) is None:
        raise hidden()
    return publications


def _basis(candidate):
    return LinkBasis(reason=MATCH_REASON, supporting_record_ids=[candidate], contradicting_record_ids=[])


def _link_dtos(tx, row, publications):
    historical = tx.execute(
        select(*LINK_COLUMNS).where(IdentityLink.investigation_id == row["id"])
        .order_by(IdentityLink.created_at, IdentityLink.id).limit(CAP + 1)
    ).mappings().all()
    if len(historical) > CAP:
        raise invalid_history()
    if not historical:
        if row["outcome"] in {"candidates_found", "ambiguous"}:
            raise invalid_history()
        return []

    anchor = row["anchor_record_id"]
    left_ids = {entry["left_claim_id"] for entry in historical}
    right_ids = {entry["right_claim_id"] for entry in historical}
    left = permitted_claim_records(tx, left_ids, publications)
    destinations = {release: publications[release] for release in row["scope_snapshot_ids"]}
    right = permitted_claim_records(tx, right_ids, destinations)
    if set(left) != left_ids or set(right) != right_ids:
        raise hidden()
    expected = "ambiguous" if len(set(right.values())) > 1 else "candidates_found"
    if row["outcome"] != expected:
        raise invalid_history()

    by_id = {entry["id"]: entry for entry in historical}
    successors = {}
    roots = set()
    result = []
    for entry in historical:
        pair = entry["left_claim_id"], entry["right_claim_id"]
        candidate = right[pair[1]]
        basis = _basis(candidate)
        if (left[pair[0]] != anchor or candidate == anchor or entry["status"] not in {"suggested", "disputed"}
                or entry["basis"] != basis.model_dump(mode="json")):
            raise invalid_history()
        predecessor = entry["supersedes_id"]
        if predecessor is None:
            if pair in roots:
                raise invalid_history()
            roots.add(pair)
        else:
            previous = by_id.get(predecessor)
            if predecessor in successors or previous is None or (
                previous["left_claim_id"], previous["right_claim_id"]
            ) != pair:
                raise invalid_history()
            successors[predecessor] = entry["id"]
        result.append(Link(**{**entry, "basis": basis}))
    # Each permitted chain has one initial assessment and can only branch to
    # one successor. Any component without a root is corrupt.
    visited = 0
    for entry in historical:
        if entry["supersedes_id"] is None:
            current = entry["id"]
            while current is not None:
                visited += 1
                current = successors.get(current)
    if visited != len(historical):
        raise invalid_history()
    return result


def _render(tx, row, publications):
    return Investigation(**row, links=_link_dtos(tx, row, publications))


def create_investigation(database, access, principal, purpose, payload, request_id):
    approved = approved_catalog()
    anchor = payload.anchor_record_id
    scope_ids = sorted(payload.scope_snapshot_ids)
    with database.transaction() as tx:
        tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
        release = anchor_release(tx, anchor)
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        if release is None:
            raise hidden()
        try:
            lock_releases(tx, release, *scope_ids)
        except EvidenceError as error:
            if error.code != "RIGHTS_DENIED":
                raise
            raise hidden() from None
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        as_of = tx.scalar(select(func.clock_timestamp()))
        publications = _scope(tx, approved, anchor, release, scope_ids, purpose, as_of)
        pairs = []
        if not has_usable_claim(tx, anchor):
            outcome = "not_checked"
        else:
            pairs = exact_pairs(tx, anchor, {key: publications[key] for key in scope_ids}, CAP + 1)
            if len(pairs) > CAP:
                raise ApiProblem(422, ErrorCode.SCOPE_TOO_BROAD, "Investigation exceeds the diagnostic scope limit")
            occurrences = {pair[2] for pair in pairs}
            if len(occurrences) > 1:
                outcome = "ambiguous"
            else:
                outcome = "candidates_found" if occurrences else "no_match_in_scope"
        row = tx.execute(insert(IdentityInvestigation).values(
            id=uuid4(), anchor_record_id=anchor, scope_snapshot_ids=scope_ids,
            method=METHOD, method_version=VERSION, outcome=outcome, reason=REASONS[outcome], created_by=principal.user_id,
        ).returning(*INV_COLUMNS)).mappings().one()
        if pairs:
            tx.execute(insert(IdentityLink), [
                {"id": uuid4(), "investigation_id": row["id"], "left_claim_id": left, "right_claim_id": right,
                 "basis": _basis(candidate).model_dump(mode="json")}
                for left, right, candidate in pairs
            ])
        write_audit(tx, action="identity_investigate", outcome="success", actor_id=principal.user_id,
                    resource_id=row["id"], request_id=request_id)
        return _render(tx, row, publications)


def read_diagnostic(tx, approved, principal, investigation_id, purpose, as_of):
    """Identity-owned read port for a caller holding a current principal and read snapshot."""
    require_role(principal, "admin", "researcher")
    row = tx.execute(select(*INV_COLUMNS).where(
        IdentityInvestigation.id == investigation_id, IdentityInvestigation.created_by == principal.user_id,
    )).mappings().one_or_none()
    if row is None:
        raise hidden()
    scope = row["scope_snapshot_ids"]
    if not 1 <= len(scope) <= 50 or None in scope or scope != sorted(set(scope)):
        raise invalid_history()
    release = anchor_release(tx, row["anchor_record_id"])
    if release is None:
        raise hidden()
    publications = _scope(tx, approved, row["anchor_record_id"], release, scope, purpose, as_of)
    if ((row["method"], row["method_version"]) != (METHOD, VERSION)
            or row["outcome"] not in REASONS or row["reason"] != REASONS[row["outcome"]]):
        raise invalid_history()
    return _render(tx, row, publications)


def investigation(database, access, principal, investigation_id, purpose):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        return read_diagnostic(tx, approved, principal, investigation_id, purpose, as_of)
