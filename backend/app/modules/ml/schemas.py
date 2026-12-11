from typing import Annotated, Literal
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, field_validator

from app.core.contract import baseline
from app.core.errors import ApiProblem, ErrorCode

# This vocabulary is the input envelope for an unavailable endpoint. It is
# derived from the producer contract and never passed to a model or runner.
FEATURE_SCHEMA = baseline()["components"]["schemas"]["PredictionInput"]["properties"]["features"]
FEATURE_NAMES = frozenset(FEATURE_SCHEMA["properties"])
Limitation = Annotated[str, Field(max_length=2000)]
Score = Annotated[float, Field(ge=0, le=1)]


class PredictionScores(BaseModel):
    model_config = ConfigDict(extra="forbid")

    S: Score
    I: Score
    R: Score


class Prediction(BaseModel):
    """Wire envelope shared by the comparison and conditional prediction contracts."""

    model_config = ConfigDict(extra="forbid")

    id: UUID
    case_id: UUID
    model_version_id: UUID
    input_origin: Literal["user_asserted", "source_referenced"]
    target_antibiotic: Literal["ceftazidime"]
    predicted_class: Literal["S", "I", "R"]
    scores: PredictionScores | None
    limitations: list[Limitation]
    created_at: AwareDatetime


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    model_key: Annotated[str, Field(max_length=100)]
    version: Annotated[str, Field(max_length=100)]
    model_kind: Literal["phenotypic_ast"]
    target_antibiotic: Literal["ceftazidime"]
    feature_columns: list[Annotated[str, Field(max_length=200)]]
    status: Literal["disabled", "available", "retired"]
    evaluation_status: Literal["reported_exploratory"]
    limitations: list[Limitation]


class ModelPage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[Model]
    limit: Annotated[int, Field(ge=1, le=100)]
    offset: Annotated[int, Field(ge=0)]
    has_more: bool


class PredictionInput(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)

    model_version_id: UUID
    input_origin: Literal["user_asserted"]
    features: dict[str, Literal["S", "I", "R"] | None]

    @field_validator("features")
    @classmethod
    def documented_features(cls, features):
        if not features.keys() <= FEATURE_NAMES:
            raise ValueError("Unknown feature")
        if all(value is None for value in features.values()):
            raise ApiProblem(422, ErrorCode.INSUFFICIENT_INPUT, "At least one feature value is required")
        return features

    @classmethod
    def __get_pydantic_json_schema__(cls, schema, handler):
        result = handler(schema)
        result["properties"]["features"] = FEATURE_SCHEMA
        return result
