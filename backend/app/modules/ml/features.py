"""Internal wire-contract snapshots. No model loading, scientific mapping or inference."""
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
from typing import Literal
from uuid import UUID

from app.modules.ml.schemas import FEATURE_NAMES, PredictionInput


_SPEC = (Path(__file__).resolve().parents[4] / "docs/resistmap/04_backend_architecture"
         / "BE-04_ML_Feature_Contract.json")


@dataclass(frozen=True, slots=True)
class Contract:
    columns: tuple[str, ...]
    missing: str
    status: str


@lru_cache(maxsize=1)
def candidate_contract() -> Contract:
    """Load BE-04 only on explicit component use. OpenAPI checks membership, never order."""
    spec = json.loads(_SPEC.read_bytes())
    columns = tuple(spec["feature_columns"])
    if (len(columns) != len(FEATURE_NAMES) or set(columns) != FEATURE_NAMES
            or spec["accepted_input_categories"] != ["S", "I", "R", None]
            or spec["minimum_nonmissing_engineering_floor"] != 1
            or spec["missing_value_internal"] != "missing"
            or spec["status"] != "candidate_not_runtime_verified"):
        raise ValueError("Incompatible candidate input contract")
    return Contract(columns, spec["missing_value_internal"], spec["status"])


@dataclass(frozen=True, slots=True)
class FieldValue:
    name: str
    supplied: bool
    value: Literal["S", "I", "R"] | None

    @property
    def missing(self) -> bool:
        return self.value is None


@dataclass(frozen=True, slots=True)
class InputSnapshot:
    model_version_id: UUID
    input_origin: Literal["user_asserted"]
    fields: tuple[FieldValue, ...]

    def encoded(self) -> bytes:
        # A sparse, round-trippable DTO. Explicit null survives and omitted keys stay absent.
        payload = {
            "model_version_id": str(self.model_version_id),
            "input_origin": self.input_origin,
            "features": {f.name: f.value for f in self.fields if f.supplied},
        }
        return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")

    @property
    def input_sha256(self) -> str:
        return sha256(self.encoded()).hexdigest()


def prepare_input(request: PredictionInput) -> InputSnapshot:
    # PredictionInput owns a mutable mapping. Validate an independent copy at this boundary.
    checked = PredictionInput.model_validate(dict(request))
    fields = tuple(FieldValue(name, name in checked.features, checked.features.get(name))
                   for name in candidate_contract().columns)
    return InputSnapshot(checked.model_version_id, checked.input_origin, fields)
