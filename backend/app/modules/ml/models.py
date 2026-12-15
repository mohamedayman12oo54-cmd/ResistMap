"""Append-only record of model predictions made inside a research case."""
from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, Text, Uuid, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.core.models import Base


class ModelPrediction(Base):
    __tablename__ = "model_predictions"
    __table_args__ = (
        CheckConstraint("input_origin = 'user_asserted'", name="ck_prediction_origin"),
        CheckConstraint("predicted_class IN ('S','I','R')", name="ck_prediction_class"),
        CheckConstraint("case_version > 0", name="ck_prediction_version"),
        CheckConstraint("input_sha256 ~ '^[0-9a-f]{64}$'", name="ck_prediction_digest"),
        CheckConstraint("jsonb_typeof(features) = 'object' AND octet_length(features::text) <= 4096",
                        name="ck_prediction_features"),
        CheckConstraint("jsonb_typeof(scores) = 'object' AND scores ?& ARRAY['S','I','R'] "
                        "AND scores - ARRAY['S','I','R'] = '{}'::jsonb", name="ck_prediction_scores"),
        Index("ix_predictions_case_created", "case_id", "created_at", "id"),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True)
    case_id: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.research_cases.id"))
    requested_by: Mapped[UUID] = mapped_column(Uuid, ForeignKey("public.users.id"))
    case_version: Mapped[int] = mapped_column(Integer)
    model_version_id: Mapped[UUID] = mapped_column(Uuid)
    input_origin: Mapped[str] = mapped_column(Text)
    input_sha256: Mapped[str] = mapped_column(Text)
    features: Mapped[dict] = mapped_column(JSONB)
    predicted_class: Mapped[str] = mapped_column(Text)
    scores: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


ML_TABLES = (ModelPrediction,)
