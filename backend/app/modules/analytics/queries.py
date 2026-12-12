"""Scalar aggregates over one already authorized Evidence publication."""
from sqlalchemy import func, select

from app.modules.evidence.models import DataQualityFlag, SourceRecord


def occurrence_counts(release_id, run_id):
    has_flag = select(DataQualityFlag.id).where(
        DataQualityFlag.source_record_id == SourceRecord.id,
    ).exists()
    return select(
        func.count().label("source_row_count"),
        func.count().filter(SourceRecord.record_kind == "genome_metadata").label("genome_metadata_row_count"),
        func.count().filter(SourceRecord.record_kind == "ast").label("ast_row_count"),
        func.count().filter(SourceRecord.record_kind == "crosswalk").label("crosswalk_row_count"),
        func.count().filter(has_flag).label("flagged_source_row_count"),
    ).select_from(SourceRecord).where(
        SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id,
    )
