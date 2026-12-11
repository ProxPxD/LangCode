from pydantic import MISSING, BaseModel, ConfigDict, Field, RootModel

from . import keywords
from .key_autoexpansion import IKeyAutoExpansion
lazy from .types import ADict, ADlict


# BEG Meta
class IMetaProj(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    name: str | None = Field(default=None)
    descr: MISSING | str | None = Field(default=None)

class IMetaLang(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    name: MISSING | str | None = Field(default=None)
    descr: MISSING | str | None = Field(default=MISSING)

class IMeta(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    proj: IMetaProj = Field(default_factory=IMetaProj)
    lang: IMetaLang | str | MISSING | None = Field(default=MISSING)

# END Meta
# BEG Structant

class ISource(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class IObject(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class ITarget(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class IEme(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    source: ISource | MISSING | None = Field(
        validation_alias=keywords.Structant.SOURCE,
        default=MISSING,
    )
    object: IObject | MISSING | None = Field(
        validation_alias=keywords.Structant.OBJECT,
        default=MISSING,
    )
    target: ITarget | MISSING | None = Field(
        validation_alias=keywords.Structant.TARGET,
        default=MISSING,
    )

# TODO: Add allowing putting a list into IEme

# END Structant
# BEG Top

class IProj(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    meta: IMeta = Field(default_factory=IMeta)
    emes: ADlict[IEme | str | None]
    __pydantic_extra__: ADict[IEme | str | None] = Field(init=False)


class InputSpec(RootModel[dict[str, IProj]]):
    pass

# END Top
