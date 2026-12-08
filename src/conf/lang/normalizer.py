lazy from conf.lang.schemas import CanonicalSpec, InputSpec


class LangSpecNormalizer:
    def __init__(self) -> None:
        pass

    def normalize(self, spec: InputSpec) -> CanonicalSpec:
        ...
