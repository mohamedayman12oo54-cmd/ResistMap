"""Descriptive aggregates over one already authorized Evidence publication."""
from sqlalchemy import func, select

from app.modules.evidence.models import ASTObservation, DataQualityFlag, SourceRecord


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


MAX_GROUPS = 200
AST_COLUMNS = {
    "phenotype_raw": ASTObservation.phenotype_raw,
    "antibiotic_raw": ASTObservation.antibiotic_raw,
    "method_raw": ASTObservation.method_raw,
}


def _groups(base, column, count):
    key = column.collate("C").label("raw_value")
    return (base.with_only_columns(key, count.label("count"), maintain_column_froms=True)
            .group_by(key).order_by(key.asc().nulls_first()).limit(MAX_GROUPS + 1))


def distribution_queries(release_id, run_id, group_by, antibiotic_raw):
    scope = select(SourceRecord.id).where(
        SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id,
    )
    if group_by == "rule_code":
        denominator = scope.with_only_columns(func.count(SourceRecord.id))
        flagged = scope.join(DataQualityFlag, DataQualityFlag.source_record_id == SourceRecord.id)
        return denominator, _groups(flagged, DataQualityFlag.rule_code, func.count(SourceRecord.id.distinct()))

    ast = scope.where(SourceRecord.record_kind == "ast").outerjoin(
        ASTObservation, ASTObservation.source_record_id == SourceRecord.id,
    )
    # Check completeness before filtering, even if a missing projection would not match.
    count = func.count()
    if antibiotic_raw is not None:
        match = ASTObservation.antibiotic_raw.collate("C") == antibiotic_raw
        count = count.filter(match)
        filtered = ast.where(match)
    else:
        filtered = ast
    denominator = ast.with_only_columns(
        count, func.count().filter(ASTObservation.source_record_id.is_(None)), maintain_column_froms=True,
    )
    return denominator, _groups(filtered, AST_COLUMNS[group_by], func.count())
