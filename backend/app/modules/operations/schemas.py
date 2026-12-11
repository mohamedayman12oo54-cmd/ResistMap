from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class Health(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["ok", "unavailable"]


class Capabilities(BaseModel):
    model_config = ConfigDict(extra="forbid")

    data_mode: Literal["synthetic_only"]
    genomic: Literal["unavailable"]
    surveillance: Literal["out_of_scope"]
    ml: Literal["disabled", "unavailable", "available"]
    external_disclosure: Literal["disabled"]
    contract_version: Annotated[str, Field(max_length=30)]
