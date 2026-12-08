from conf.lang.norm_context import NormContext
from conf.lang.schemas.canonical import CMeta, CanonicalSpec, CLang
from conf.lang.schemas.input import ILang, IMeta, InputSpec


class LangSpecNormalizer:
    def __init__(self) -> None:
        pass

    def norm(self, spec: InputSpec) -> CanonicalSpec:
        ctx = NormContext()
        return self._norm_spec(spec, ctx)

    def _norm_spec(self, spec: InputSpec, ctx: NormContext) -> CanonicalSpec:
        return CanonicalSpec([
            self._norm_proj(lang_spec, ctx.with_(proj_filename=filename))
            for filename, lang_spec in spec.root.items()
        ])

    def _norm_proj(self, spec: ILang, ctx: NormContext) -> CLang:
        return CLang(
            meta=self._norm_meta(spec.meta, ctx),
        )

    def _norm_meta(self, spec: IMeta, ctx: NormContext) -> CMeta:
        ...
