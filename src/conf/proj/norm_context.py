from dataclasses import dataclass, replace
lazy from typing import Any

UNSET = sentinel('UNSET')


@dataclass(frozen=True, slots=True)
class NormContext:
    proj_filename: str | UNSET = UNSET

    def with_(self, **kwargs: Any) -> NormContext:
        if any(name for name in kwargs.values() if getattr(self, name) is not UNSET):
            raise ValueError('Tried to replace a set value')
        return replace(self, **kwargs)

    def replace(self, **kwargs: Any) -> NormContext:
        return replace(self, **kwargs)

