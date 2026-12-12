"""Resolve current publication rights before computing descriptive counts."""
from contextlib import contextmanager

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.analytics.queries import MAX_GROUPS, distribution_queries, occurrence_counts
from app.modules.analytics.schemas import Analytics, CountGroup, Overview
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.service import integrity_error, selected_publication

LIMITATIONS = (
    "Counts describe source-record occurrences in one selected synthetic demonstration release.",
    "Duplicate occurrences are retained. These counts do not estimate unique biological isolates.",
    "Quality flags describe engineering data quality. The overview does not support scientific validation, "
    "clinical interpretation, genomic analysis, surveillance, or machine-learning predictions.",
)


@contextmanager
def _publication(database, access, principal, release_id, purpose):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        permitted = permitted_publications(
            tx, approved, purpose, as_of, require_analyze=True, release_ids=(release_id,),
        )
        yield tx, selected_publication(permitted, release_id)


def overview(database, access, principal, release_id, purpose):
    with _publication(database, access, principal, release_id, purpose) as (tx, (run_id, _)):
        counts = tx.execute(occurrence_counts(release_id, run_id)).mappings().one()
        return Overview(release_id=release_id, source_kind="synthetic", limitations=list(LIMITATIONS), **counts)


AST_LIMITS = (
    "Synthetic demonstration counts of recorded AST source occurrences retain duplicates.",
    "Raw labels are unnormalized. Missing and empty values are separate groups.",
    "Counts establish neither clinical interpretation, resistance prevalence nor biological uniqueness.",
)
QUALITY_LIMITS = (
    "The denominator includes all source occurrences in this synthetic release, including unflagged rows.",
    "Each rule counts distinct affected rows. Groups overlap, so one row can contribute to several rules.",
    "Flags describe engineering data quality. Absence of flags does not establish scientific validation.",
)


def distribution(database, access, principal, release_id, purpose, group_by, antibiotic_raw=None):
    with _publication(database, access, principal, release_id, purpose) as (tx, (run_id, kind)):
        counts, grouped = distribution_queries(release_id, run_id, group_by, antibiotic_raw)
        quality = group_by == "rule_code"
        if quality:
            denominator = tx.scalar(counts)
        else:
            denominator, missing = tx.execute(counts).one()
            if missing or (denominator and kind != "ast"):
                raise integrity_error()
        rows = tx.execute(grouped).mappings().all()
        if len(rows) > MAX_GROUPS:
            raise ApiProblem(422, ErrorCode.SCOPE_TOO_BROAD, "Distribution exceeds the group limit")
        return Analytics(
            release_ids=[release_id], source_kind="synthetic", denominator=denominator,
            count_unit="source_rows", group_by=group_by, groups=[CountGroup(**row) for row in rows],
            limitations=list(QUALITY_LIMITS if quality else AST_LIMITS),
        )
