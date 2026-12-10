from pydantic import BaseModel, Field, RootModel

from .key_expandor_mixin import IKeyAutoExpansion


class IMetaProj(IKeyAutoExpansion, BaseModel):
    name: str | None = Field(default=None)
    descr: str | None = Field(default=None)

class IMetaLang(IKeyAutoExpansion, BaseModel):
    name: str | None = Field(default=None)
    descr: str | None = Field(default=None)

class IMeta(IKeyAutoExpansion, BaseModel):
    proj: IMetaProj = Field(default_factory=IMetaProj)
    lang: IMetaLang = Field(default_factory=IMetaLang)

class ILang(IKeyAutoExpansion, BaseModel):
    meta: IMeta = Field(default_factory=IMeta)


class InputSpec(RootModel[dict[str, ILang]]):
    pass
