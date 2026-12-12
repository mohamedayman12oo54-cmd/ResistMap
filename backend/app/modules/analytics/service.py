"""Resolve current publication rights before computing descriptive counts."""
from app.modules.access.service import require_role
from app.modules.analytics.queries import occurrence_counts
from app.modules.analytics.schemas import Overview
from app.modules.evidence.queries import approved_catalog, permitted_publications, read_snapshot
from app.modules.evidence.service import selected_publication

LIMITATIONS = (
    "Counts describe source-record occurrences in one selected synthetic demonstration release.",
    "Duplicate occurrences are retained. These counts do not estimate unique biological isolates.",
    "Quality flags describe engineering data quality. The overview does not support scientific validation, "
    "clinical interpretation, genomic analysis, surveillance, or machine-learning predictions.",
)


def overview(database, access, principal, release_id, purpose):
    approved = approved_catalog()
    with read_snapshot(database) as (tx, as_of):
        _, principal = access.revalidate_principal(tx, principal)
        require_role(principal, "admin", "researcher")
        permitted = permitted_publications(
            tx, approved, purpose, as_of, require_analyze=True, release_ids=(release_id,),
        )
        run_id, _ = selected_publication(permitted, release_id)
        counts = tx.execute(occurrence_counts(release_id, run_id)).mappings().one()
        return Overview(release_id=release_id, source_kind="synthetic", limitations=list(LIMITATIONS), **counts)
