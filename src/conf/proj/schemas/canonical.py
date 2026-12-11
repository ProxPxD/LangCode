
from pydantic import MISSING, BaseModel, ConfigDict, Field, RootModel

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
    descr: str | None = Field()

class CMeta(BaseModel):
    model_config = ConfigDict(extra='allow')

    proj: CMetaProj = Field(default_factory=CMetaProj)
    lang: CMetaLang | MISSING = Field(default_factory=MISSING)

# END Meta
# BEG Structant

class CSource(BaseModel):
    ...

class CObject(BaseModel):
    ...

class CTarget(BaseModel):
    ...

class CEme(BaseModel):
    model_config = ConfigDict(extra='allow')

    source: CSource | MISSING | None = Field(default=MISSING)
    object: CObject | MISSING | None = Field(default=MISSING)
    target: CTarget | MISSING | None = Field(default=MISSING)


# END Structant
# BEG Top
class CProj(BaseModel):
    meta: CMeta
    emes: list[CEme]

class CanonicalSpec(RootModel[list[CProj]]):
    model_config = model_config
# END Top
