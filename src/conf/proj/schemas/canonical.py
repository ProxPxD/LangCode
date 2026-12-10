
from pydantic import BaseModel, ConfigDict, Field, RootModel

model_config = ConfigDict(
    extra='forbid',
    strict=True,
    frozen=True,
)

# BEG Meta
class CMetaProj(BaseModel):
    name: str | None = Field()
    descr: str | None = Field()

class CMetaLang(BaseModel):
    name: str | None = Field()
    descr: str | None= Field()

class CMeta(BaseModel):
    model_config = ConfigDict(extra='allow')

    proj: CMetaProj = Field(default_factory=CMetaProj)
    lang: CMetaLang = Field(default_factory=CMetaLang)

# END Meta
# BEG Structant

class ISource(BaseModel):
    ...

class IObject(BaseModel):
    ...

class ITarget(BaseModel):
    ...

class CStructant(BaseModel):
    model_config = ConfigDict(extra='allow')
    source: ISource | None
    object: IObject | None
    target: ITarget | None


# END Structant
# BEG Top
class CLang(BaseModel):
    meta: CMeta
    structants: list[CStructant]

class CanonicalSpec(RootModel[list[CLang]]):
    model_config = model_config
# END Top
