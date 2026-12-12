from pydantic import MISSING, BaseModel, ConfigDict, Field, RootModel, field_validator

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

    names: str | list[str] | MISSING = Field(validation_alias=keywords.Source.NAMES)
    __pydantic_extra__: ADict[str | list[str] | None] = Field(init=False)

class IObject(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

class ITarget(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

type IEmeSourceType = ISource | str | list[str | ADict[str | list[str]]] | MISSING | None
type IEmeObjectType = IObject | MISSING | None
type IEmeTargetType = ITarget | MISSING | None
class IEme(IKeyAutoExpansion, BaseModel):
    model_config = ConfigDict(extra='allow')

    source: IEmeSourceType = Field(
        validation_alias=keywords.Structant.SOURCE,
        default=MISSING,
    )
    object: IEmeObjectType = Field(
        validation_alias=keywords.Structant.OBJECT,
        default=MISSING,
    )
    target: IEmeTargetType = Field(
        validation_alias=keywords.Structant.TARGET,
        default=MISSING,
    )

    @field_validator('source', mode='after')
    @classmethod
    def validate_source(cls, source: IEmeSourceType) -> IEmeSourceType:
        match source:
            case []: raise ValueError('Source list cannot be empty! Leave the field empty if no source needed!')
            case [dict(), *_] if any(len(subdict) != 1 for subdict in source):
                raise ValueError('Immediate named source args list has to contain one name for every element!')
        return source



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
