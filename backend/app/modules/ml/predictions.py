"""Case-scoped predictions: access checks, isolated inference, append-only record."""
import hashlib
import json
from uuid import uuid4

from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError

from app.core.errors import ApiProblem, ErrorCode
from app.modules.access.service import require_role
from app.modules.ml.models import ModelPrediction
from app.modules.ml.runtime import LIMITATIONS
from app.modules.ml.schemas import Model, ModelPage, Prediction, PredictionInput, PredictionScores
from app.modules.operations.service import write_audit
from app.modules.research.policies import require_version, require_version_capacity, require_writer, visible_case
from app.modules.research.service import advance_case_version, locked_case

TARGET = "ceftazidime"


def list_models(runtime, limit, offset):
    meta = runtime.metadata()
    items = []
    if meta is not None:
        items = [Model(
            id=meta["model_version_id"], model_key=meta["model_key"], version=meta["version"],
            model_kind="phenotypic_ast", target_antibiotic=TARGET, feature_columns=meta["feature_columns"],
            status="available", evaluation_status="reported_exploratory",
            limitations=[*LIMITATIONS, meta["evaluation"]],
        )]
    page = items[offset:offset + limit]
    return ModelPage(items=page, limit=limit, offset=offset, has_more=offset + limit < len(items))


def _dto(row):
    return Prediction(
        id=row["id"], case_id=row["case_id"], model_version_id=row["model_version_id"],
        input_origin=row["input_origin"], target_antibiotic=TARGET, predicted_class=row["predicted_class"],
        scores=PredictionScores(**row["scores"]), limitations=list(LIMITATIONS), created_at=row["created_at"],
    )


def list_predictions(database, access, principal, case_id, limit, offset):
    with database.transaction() as tx:
        _, principal = access.verify_for_write(tx, principal)
        visible_case(tx, principal, case_id)
        rows = tx.execute(
            select(*ModelPrediction.__table__.columns).where(ModelPrediction.case_id == case_id)
            .order_by(ModelPrediction.created_at.desc(), ModelPrediction.id.desc()).limit(limit + 1).offset(offset)
        ).mappings().all()
    return {"items": [_dto(r) for r in rows[:limit]], "limit": limit, "offset": offset, "has_more": len(rows) > limit}


def infer(database, access, principal, runtime, case_id, payload: PredictionInput, expected, request_id):
    if runtime.capability() != "available":
        raise ApiProblem(503, ErrorCode.FEATURE_DISABLED, "Prediction capability is disabled")
    if payload.model_version_id != runtime.model_version_id():
        raise ApiProblem(404, ErrorCode.NOT_FOUND, "Resource unavailable")
    # Phase 1: authorise and pre-check without holding locks during inference.
    with database.transaction() as tx:
        _, principal = access.verify_for_write(tx, principal)
        require_role(principal, "admin", "researcher")
        case = visible_case(tx, principal, case_id)
        require_writer(case, principal)
        require_version(case, expected)
    features = {k: v for k, v in payload.features.items() if v is not None}
    result = runtime.predict(features)
    digest = hashlib.sha256(json.dumps(
        {"model_version_id": str(payload.model_version_id), "features": features},
        sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    # Phase 2: lock the case, re-verify the version, record and advance.
    try:
        with database.transaction() as tx:
            tx.execute(text("SET TRANSACTION ISOLATION LEVEL READ COMMITTED"))
            _, principal = access.verify_for_write(tx, principal)
            require_role(principal, "admin", "researcher")
            case, principal = locked_case(tx, access, principal, case_id)
            require_writer(case, principal)
            require_version(case, expected)
            require_version_capacity(case)
            values = {
                "id": uuid4(), "case_id": case_id, "requested_by": principal.user_id,
                "case_version": case["version"], "model_version_id": payload.model_version_id,
                "input_origin": payload.input_origin, "input_sha256": digest, "features": features,
                "predicted_class": result.predicted_class, "scores": result.scores.model_dump(),
            }
            tx.execute(ModelPrediction.__table__.insert().values(**values))
            created_at = tx.scalar(select(func.clock_timestamp()))
            version = advance_case_version(tx, case_id)
            write_audit(tx, action="prediction_create", outcome="success", actor_id=principal.user_id,
                        resource_id=values["id"], request_id=request_id)
    except IntegrityError:
        raise ApiProblem(409, ErrorCode.STATE_CONFLICT, "Prediction could not be recorded") from None
    return _dto({**values, "created_at": created_at}), version
