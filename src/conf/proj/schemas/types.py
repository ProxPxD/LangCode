from typing import Any

type ADict[T] = dict[str, T]
type ADlict[T] = ADict[T] | list[T]
type DictDict = ADict[dict]
type DictList = list[ADict]
