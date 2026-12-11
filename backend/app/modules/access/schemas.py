from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, SecretStr, StringConstraints

Role = Literal["admin", "researcher"]


class Login(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)

    username: Annotated[str, StringConstraints(min_length=1, max_length=100)]
    password: Annotated[SecretStr, Field(min_length=1, max_length=1024)]


class User(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    username: Annotated[str, Field(max_length=100)]
    role: Role


class Session(BaseModel):
    model_config = ConfigDict(extra="forbid")

    user: User
    csrf_token: Annotated[str, Field(max_length=200)]
