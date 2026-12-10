lazy from .norm_context import NormContext
lazy from .schemas.canonical import CanonicalSpec, CLang, CMeta
lazy from .schemas.input import IMeta, InputSpec, IProj


class ProjSpecNormalizer:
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

    def _norm_proj(self, spec: IProj, ctx: NormContext) -> CLang:
        return CLang(
            meta=self._norm_meta(spec.meta, ctx),
        )

    def _norm_meta(self, spec: IMeta, ctx: NormContext) -> CMeta:
        ...
