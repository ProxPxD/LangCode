from dataclasses import dataclass, replace
lazy from typing import Any

UNSET = sentinel('UNSET')


@dataclass(frozen=True, slots=True)
class NormContext:
    proj_filename: str | UNSET = UNSET
    unused_entry_key: str | UNSET = UNSET
    eme_lineage: tuple = ()

    def with_(self, **kwargs: Any) -> NormContext:
        if any(name for name in kwargs.values() if getattr(self, name) is not UNSET):
            raise ValueError('Tried to replace a set value')
        return replace(self, **kwargs)

    def unset(self, **kwargs: None) -> NormContext:
        return self.with_(**dict.fromkeys(kwargs.keys(), UNSET))

    def add(self, **kwargs) -> NormContext:
        to_add_tos = {name: (*getattr(self, name), val) for name, val in kwargs}
        return self.replace(**to_add_tos)

    def replace(self, **kwargs: Any) -> NormContext:
        return replace(self, **kwargs)

