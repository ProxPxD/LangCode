from itertools import chain, repeat

import funcy as f
import pydantic
from pydantic import MISSING
lazy from pydash import chain as c, py_
import pydash
lazy from toolz import valmap

from .schemas.consts import C
from .schemas.types import is_dictlist
lazy from .norm_context import NormContext
lazy from .schemas.canonical import CanonicalSpec, CEme, CMeta, CMetaLang, CMetaProj, CObject, CProj, CSource, CTarget
lazy from .schemas.input import IEme, IEmeSourceType, IMeta, IMetaLang, IMetaProj, ISource, InputSpec, IObject, IProj, ITarget


def to_list(val) -> list[str]:
    return [val] if isinstance(val, str) else list(val)


class ProjSpecNormalizer:
    def __init__(self) -> None:
        pass

    def norm(self, spec: InputSpec) -> CanonicalSpec:
        ctx = NormContext()
        return self._norm_spec(spec, ctx)

    # BEG Top
    def _norm_spec(self, spec: InputSpec, ctx: NormContext) -> CanonicalSpec:
        return CanonicalSpec([
            self._norm_proj(lang_spec, ctx.with_(proj_filename=filename))
            for filename, lang_spec in spec.root.items()
        ])

    def _norm_proj(self, spec: IProj, ctx: NormContext) -> CProj:
        extras = spec.model_extra or {}
        all_emes = chain(
            zip(repeat(None), spec.emes),
            extras.items(),
        )
        return CProj(
            meta=self._norm_meta(spec.meta, ctx),
            emes=[
                self._norm_eme(spec, ctx.with_(unused_entry_key=name))
                for name, spec in all_emes
            ],
        )
    # END Top

    # BEG Meta
    def _norm_meta(self, spec: IMeta, ctx: NormContext) -> CMeta:
        return CMeta(
            proj=self._norm_meta_proj(spec.proj, ctx),
            lang=self._norm_meta_lang(spec.lang, ctx),
        )

    def _norm_meta_proj(self, spec: IMetaProj, ctx: NormContext) -> CMetaProj:
        return CMetaProj(
            name=spec.name or ctx.proj_filename,
            descr=spec.descr,
        )

    def _norm_meta_lang(self, spec: IMetaLang | MISSING | str | None, ctx: NormContext) -> CMetaLang | MISSING:
        if spec in {MISSING, None}:
            return MISSING
        if isinstance(spec, str):
            spec = IMetaLang(name=spec)
        assert isinstance(spec, IMetaLang)  # noqa: S101
        return CMetaLang(
            name=spec.name or ctx.proj_filename,
            descr=spec.descr,
        )
    # END Meta

    def _norm_eme(self, spec: IEme | str | None, ctx: NormContext) -> CEme:
        match spec:
            case None:
                return CEme()
            case str():
                return CEme(object=self._norm_object(IObject(spec), ctx))  # TODO
            case _:
                extras = spec.model_extra or {}
                return CEme(
                    source=self._norm_source(spec.source, ctx),
                    object=self._norm_object(spec.object, ctx),
                    target=self._norm_target(spec.target, ctx),
                )

    def _norm_source(self, spec: IEmeSourceType, _ctx: NormContext) -> CSource | MISSING:
        match spec:
            case pydantic.MISSING | None: return MISSING
            case str() as feature: return CSource(names=[C.ARG], *{C.ARG: [feature]})
            case [str(), *_] as features: return CSource(names=[C.ARG], *{C.ARG: features})
            case list() as dictlist if is_dictlist(dictlist):
                return CSource(
                    names=[*list(subdict) for subdict in dictlist],
                    **valmap(to_list, f.join(dictlist)),
                )
            case ISource():
                kwargs: dict = spec.model_extra if spec.model_extra not in {MISSING, None} else {}  # pyright: ignore[reportAssignmentType]
                spec_names = to_list(spec.names) if spec.names not in {MISSING, None} else list(kwargs)
                return CSource(
                    names=spec_names,
                    **valmap(to_list, kwargs),
                )
            case _: raise ValueError('Impossible')

    def _norm_object(self, spec: IObject | MISSING | None, ctx: NormContext) -> CObject:
        return CObject(

        )
    def _norm_target(self, spec: ITarget | MISSING | None, ctx: NormContext) -> CTarget:
        return CTarget(

        )
