from typing import Any

from pydantic import BaseModel, ConfigDict, RootModel, model_validator

lazy from . import normalizations as norm
lazy from .consts import Const
lazy from .types import DictList

model_config = ConfigDict(
    extra='forbid',
    strict=True,
    frozen=True,
)

class CMeta(BaseModel):
    ...

class CLang(BaseModel):
    meta: CMeta

class CanonicalSpec(RootModel[list[CLang]]):
    model_config = model_config
