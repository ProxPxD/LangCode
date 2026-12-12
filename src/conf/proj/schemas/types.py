from typing import Any, TypeGuard, TypeIs

type ADict[T] = dict[str, T]
type ADlict[T] = ADict[T] | list[T]
type DictDict = ADict[dict]
type DictList[T] = list[ADict[T]]


def is_dictlist(to_check: Any) -> TypeGuard[DictList]:
    if not isinstance(to_check, list):
        return False
    return all(isinstance(sub_to_check, dict) for sub_to_check in to_check)

