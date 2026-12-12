"""Scope SQL and map authorized rows to the explorer's public DTOs."""
from sqlalchemy import or_, select, tuple_
from sqlalchemy.orm import aliased

from app.core.errors import ApiProblem, ErrorCode
from app.modules.evidence.corrections import CANDIDATE_REASON
from app.modules.evidence.models import (
    ASTObservation, DataQualityFlag, DataSource, DatasetRelease, GenomeMetadata,
    IdentifierClaim, SourceCorrection, SourceRecord,
)
from app.modules.evidence.queries import exact_claims
from app.modules.evidence.schemas import (
    AST, ASTPage, Claim, ClaimPage, Correction, Flag, Genome, GenomePage, Record, RecordDetail, RecordPage,
    Release, ReleasePage, Source, SourcePage,
)

DB_TO_WIRE = {"genome_metadata": "genome", "ast": "ast", "crosswalk": "crosswalk"}
WIRE_TO_DB = {wire: physical for physical, wire in DB_TO_WIRE.items()}

FLAG_SUMMARIES = {
    "missing_reported_value": "A source field is missing or blank.",
    "measurement_uncertain": "The reported measurement does not have a scalar projection.",
    "measurement_sign_conflict": "The reported sign and measurement disagree.",
    "unsupported_label": "A source label is outside the fixture parser's recognized labels.",
    "duplicate_occurrence": "Another source occurrence has identical recorded fields.",
    "colliding_identifier": "An exact identifier claim also occurs on another source row.",
}


def unavailable():
    return ApiProblem(404, ErrorCode.NOT_FOUND, "Resource unavailable")


def integrity_error():
    return ApiProblem(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure")


def columns(entity, dto, *, derived=()):
    # Wire field names are the allowlist. Keys not in the DTO never enter these
    # result rows, including raw payloads, flag details and artifact locators.
    return [getattr(entity, name) for name in dto.model_fields if name not in derived]


RECORD_COLUMNS = columns(SourceRecord, Record, derived=("source_kind",))
AST_COLUMNS = columns(ASTObservation, AST, derived=("record",))
GENOME_COLUMNS = columns(GenomeMetadata, Genome, derived=("record",))


def field_values(dto, row, *, derived=()):
    return {name: row[name] for name in dto.model_fields if name not in derived}


def record_dto(row, kind):
    physical = row["record_kind"]
    if physical != kind or physical not in DB_TO_WIRE:
        raise integrity_error()
    return Record(
        id=row["id"], release_id=row["release_id"], row_ordinal=row["row_ordinal"],
        record_kind=DB_TO_WIRE[physical], row_sha256=row["row_sha256"], source_kind="synthetic",
    )


def ast_dto(row, record):
    value = row["parsed_value"]
    return AST(
        record=record, parsed_value=format(value, "f") if value is not None else None,
        **field_values(AST, row, derived=("record", "parsed_value")),
    )


def page(tx, stmt, page_model, convert, limit, offset):
    rows = tx.execute(stmt.offset(offset).limit(limit + 1)).mappings().all()
    return page_model(
        items=[convert(row) for row in rows[:limit]], limit=limit, offset=offset, has_more=len(rows) > limit,
    )


def sources(tx, permitted, limit, offset):
    visible_sources = select(DatasetRelease.source_id).where(DatasetRelease.id.in_(permitted))
    stmt = select(*columns(DataSource, Source)).where(DataSource.id.in_(visible_sources)).order_by(DataSource.id)
    return page(tx, stmt, SourcePage, lambda row: Source(**row), limit, offset)


def releases(tx, permitted, limit, offset):
    stmt = select(*columns(DatasetRelease, Release)).where(
        DatasetRelease.id.in_(permitted)
    ).order_by(DatasetRelease.id)
    return page(tx, stmt, ReleasePage, lambda row: Release(**row), limit, offset)


def selected_publication(permitted, release_id):
    if release_id not in permitted:
        raise unavailable()
    return permitted[release_id]


def records(tx, permitted, release_id, record_kind, limit, offset):
    run_id, kind = selected_publication(permitted, release_id)
    stmt = select(*RECORD_COLUMNS).where(SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id)
    if record_kind is not None:
        stmt = stmt.where(SourceRecord.record_kind == WIRE_TO_DB[record_kind])
    stmt = stmt.order_by(SourceRecord.row_ordinal, SourceRecord.id)
    return page(tx, stmt, RecordPage, lambda row: record_dto(row, kind), limit, offset)


def ast_observations(tx, permitted, release_id, antibiotic_raw, phenotype_raw, limit, offset):
    run_id, kind = selected_publication(permitted, release_id)
    stmt = (
        select(*RECORD_COLUMNS, *AST_COLUMNS).select_from(SourceRecord)
        .outerjoin(ASTObservation, ASTObservation.source_record_id == SourceRecord.id)
        .where(SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id,
               SourceRecord.record_kind == "ast")
        .order_by(SourceRecord.row_ordinal, SourceRecord.id)
    )
    for column, value in ((ASTObservation.antibiotic_raw, antibiotic_raw), (ASTObservation.phenotype_raw, phenotype_raw)):
        if value is not None:
            stmt = stmt.where(column.collate("C") == value)

    return page(tx, stmt, ASTPage, lambda row: observation_dto(row, kind), limit, offset)


def observation_dto(row, kind):
    if row["projection_version"] is None:
        raise integrity_error()
    return ast_dto(row, record_dto(row, kind))


def selected_ast(tx, authorized_ast_ids):
    """Project bounded AST occurrences already authorized in the caller's snapshot."""
    if not authorized_ast_ids:
        return []
    rows = tx.execute(
        select(*RECORD_COLUMNS, *AST_COLUMNS).select_from(SourceRecord)
        .outerjoin(ASTObservation, ASTObservation.source_record_id == SourceRecord.id)
        .where(SourceRecord.id.in_(authorized_ast_ids), SourceRecord.record_kind == "ast")
    ).mappings()
    by_id = {row["id"]: observation_dto(row, "ast") for row in rows}
    if len(by_id) != len(authorized_ast_ids):
        raise integrity_error()
    return [by_id[key] for key in authorized_ast_ids]


def genomes(tx, permitted, release_id, organism_raw, country_raw, limit, offset):
    run_id, kind = selected_publication(permitted, release_id)
    if kind != "genome_metadata":
        return GenomePage(items=[], limit=limit, offset=offset, has_more=False)
    scoped = (
        select(*RECORD_COLUMNS, *GENOME_COLUMNS).select_from(SourceRecord)
        .outerjoin(GenomeMetadata, GenomeMetadata.source_record_id == SourceRecord.id)
        .where(SourceRecord.release_id == release_id, SourceRecord.import_run_id == run_id,
               SourceRecord.record_kind == kind)
    )
    if tx.scalar(scoped.with_only_columns(SourceRecord.id).where(
        GenomeMetadata.source_record_id.is_(None)
    ).limit(1)) is not None:
        raise integrity_error()
    for column, value in ((GenomeMetadata.organism_raw, organism_raw), (GenomeMetadata.country_raw, country_raw)):
        if value is not None:
            scoped = scoped.where(column.collate("C") == value)
    scoped = scoped.order_by(SourceRecord.row_ordinal, SourceRecord.id)
    return page(
        tx, scoped, GenomePage,
        lambda row: Genome(record=record_dto(row, kind), **field_values(Genome, row, derived=("record",))),
        limit, offset,
    )


def _correction_scope(permitted, source_ids, *columns):
    old, new = aliased(SourceRecord), aliased(SourceRecord)
    scope = [(release, run, kind) for release, (run, kind) in permitted.items()]
    return (
        select(*columns, old.release_id.label("old_release_id"), new.release_id.label("new_release_id"))
        .select_from(SourceCorrection)
        .join(old, old.id == SourceCorrection.old_record_id)
        .join(new, new.id == SourceCorrection.new_record_id)
        .where(
            or_(old.id.in_(source_ids), new.id.in_(source_ids)),
            tuple_(old.release_id, old.import_run_id, old.record_kind).in_(scope),
            tuple_(new.release_id, new.import_run_id, new.record_kind).in_(scope),
            SourceCorrection.status == "candidate", SourceCorrection.reason.collate("C") == CANDIDATE_REASON,
            SourceCorrection.authority_ref.is_(None),
        )
    )


def correction_reference_metadata(permitted, source_ids):
    return _correction_scope(permitted, source_ids, SourceCorrection.id, SourceCorrection.old_record_id,
                             SourceCorrection.new_record_id)


def _corrections(tx, permitted, record_id):
    stmt = _correction_scope(permitted, (record_id,), *columns(SourceCorrection, Correction)).order_by(
        SourceCorrection.recorded_at, SourceCorrection.id
    )
    return [Correction(**field_values(Correction, row)) for row in tx.execute(stmt).mappings()]


def _projection(tx, entity, dto, record):
    row = tx.execute(select(*columns(entity, dto, derived=("record",))).where(
        entity.source_record_id == record.id
    )).mappings().one_or_none()
    if row is None:
        raise integrity_error()
    return ast_dto(row, record) if dto is AST else Genome(record=record, **row)


def record_detail(tx, permitted, record_id):
    scope = [(release, run) for release, (run, _) in permitted.items()]
    row = tx.execute(select(*RECORD_COLUMNS).where(
        SourceRecord.id == record_id, tuple_(SourceRecord.release_id, SourceRecord.import_run_id).in_(scope),
    )).mappings().one_or_none()
    if row is None:
        raise unavailable()
    record = record_dto(row, permitted[row["release_id"]][1])
    release = tx.execute(select(*columns(DatasetRelease, Release)).where(
        DatasetRelease.id == record.release_id
    )).mappings().one()
    claims = tx.execute(select(*columns(IdentifierClaim, Claim)).where(
        IdentifierClaim.source_record_id == record.id
    ).order_by(IdentifierClaim.field_name, IdentifierClaim.ordinal, IdentifierClaim.id)).mappings()
    flags = tx.execute(select(*columns(DataQualityFlag, Flag, derived=("summary",))).where(
        DataQualityFlag.source_record_id == record.id
    ).order_by(DataQualityFlag.rule_code, DataQualityFlag.rule_version, DataQualityFlag.id)).mappings()
    return RecordDetail(
        record=record, release=Release(**release), identifiers=[Claim(**item) for item in claims],
        quality_flags=[
            Flag(**item, summary=FLAG_SUMMARIES.get(item["rule_code"], "A technical data quality flag was recorded."))
            for item in flags
        ],
        genome=_projection(tx, GenomeMetadata, Genome, record) if record.record_kind == "genome" else None,
        ast=_projection(tx, ASTObservation, AST, record) if record.record_kind == "ast" else None,
        corrections=_corrections(tx, permitted, record.id),
    )


def identifier_search(tx, permitted, release_id, namespace, raw_value, limit, offset):
    run_id, _ = selected_publication(permitted, release_id)
    stmt = exact_claims(release_id, run_id, namespace, raw_value, *columns(IdentifierClaim, Claim))
    return page(tx, stmt, ClaimPage, lambda row: Claim(**row), limit, offset)
