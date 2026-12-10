from typing import Any, overload

from memoization import cached
lazy import funcy as f
lazy from funcy_chain import Chain as C

lazy from .consts import Const
lazy from .types import ADict, DictList

UNSET = sentinel('UNSET')

class NormalizationError(ValueError):
    pass

# Asserts

def is_not_unset(val: Any) -> bool:
    return val is not UNSET

def default_unset(val: Any, default: Any) -> Any:
    return val if val is not UNSET else default

@cached(max_size=16)
def filter_unset(*vals: Any) -> list[Any]:
    return f.lfilter(is_not_unset, vals)

def assert_exactly_one_lieu(*lieus) -> None:
    if len(filter_unset(lieus)) == 1:
        raise NormalizationError('Provide only one resolution!')

def assert_any_lieu(*lieus) -> None:
    if not any(filter_unset(lieus)):
        raise NormalizationError('Unspecified resolution! Specify lieu values!')

def assert_all_lieu(*lieus) -> None:
    if not all(filter_unset(lieus)):
        raise NormalizationError('All lieu values have to be specified!')

# Ensures

def ensure_item_is_dict(to_norm: Any, lieu_key: Any = UNSET, lieu_val: Any = UNSET, *, validate: bool = False) -> ADict:
    if validate:
        assert_exactly_one_lieu(lieu_key, lieu_val)
    match to_norm:
        case dict(): return to_norm
        case _: return {lieu_key: to_norm} if lieu_key is not UNSET else {to_norm: lieu_val}

def ensure_list_is_dict_list(to_norm: list, lieu_key: Any = UNSET, lieu_val: Any = UNSET) -> DictList:
    assert_exactly_one_lieu(lieu_key, lieu_val)
    return f.lmap(lambda item: ensure_item_is_dict(item, lieu_key, lieu_val, validate=False), to_norm)

def ensure_dict_is_dict_list(to_norm: dict, key_key: Any = UNSET, val_key: Any = UNSET) -> DictList:
    if not key_key:
        raise NormalizationError('Unspecified resolution! key_key has to be specified!')
    conflictings = (C(to_norm.values())
        .filter(f.isa(dict))
        .filter({key_key, val_key}.__contains__)
    )
    if conflictings:
        lieus = tuple(lieu for lieu in (key_key, val_key) if lieu is not UNSET)
        raise NormalizationError(f'Some subdicts already contain replacement values {lieus}: {conflictings}')
    return [
        {key_key: key, **ensure_item_is_dict(val, lieu_val=val_key, validate=False)}
        for key, val in to_norm.items()
    ]

def ensure_any_is_dict_list(to_norm: ADict | DictList | Any, key_key: Any = UNSET, val_key: Any = UNSET) -> DictList:
    val_key = default_unset(val_key, key_key)
    match to_norm:
        case list(): return ensure_list_is_dict_list(to_norm, lieu_key=val_key)
        case dict(): return ensure_dict_is_dict_list(to_norm, key_key=key_key, val_key=val_key)
        case _: return [ensure_item_is_dict(to_norm, lieu_key=key_key)]
