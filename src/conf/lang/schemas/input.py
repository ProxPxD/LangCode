
from pydantic import BaseModel, Field, RootModel

from . import keywords


class IMeta(BaseModel):
    proj_name: str = Field(validation_alias=keywords.Meta.PROJ_NAME)
    lang_name: str = Field(validation_alias=keywords.Meta.LANG_NAME)

class ILang(BaseModel):
    meta: IMeta = Field(default_factory=IMeta)


class InputSpec(RootModel[dict[str, ILang]]):
    pass

