
from pydantic import BaseModel, ConfigDict


class CanonicalSpec(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
        strict=True,
        frozen=True,
    )
