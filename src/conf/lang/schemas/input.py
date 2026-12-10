from pydantic import BaseModel, ConfigDict, Field, RootModel

from . import keywords
from .key_autoexpansion import IKeyAutoExpansion


# BEG Meta
class IMetaProj(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    name: str | None = Field(default=None)
    descr: str | None = Field(default=None)

class IMetaLang(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    name: str | None = Field(default=None)
    descr: str | None = Field(default=None)

class IMeta(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    proj: IMetaProj = Field(default_factory=IMetaProj)
    lang: IMetaLang = Field(default_factory=IMetaLang)

# END Meta
# BEG Structant

class ISource(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class IObject(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class ITarget(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class IStructant(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    source: ISource = Field(
        validation_alias=keywords.Structant.SOURCE,
        default_factory=ISource,
    )
    object: IObject = Field(
        validation_alias=keywords.Structant.OBJECT,
        default_factory=IObject,
    )
    target: ITarget = Field(
        validation_alias=keywords.Structant.TARGET,
        default_factory=ITarget,
    )


# END Structant
# BEG Top

class IProj(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    meta: IMeta = Field(default_factory=IMeta)
    structants: list[IStructant]
    __pydantic_extra__: dict[str, IStructant] = Field(init=False)


class InputSpec(RootModel[dict[str, IProj]]):
    pass

# END Top
