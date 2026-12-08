from typing import Any

type ADict[T] = dict[str, T]
type DictDict = ADict[dict]
type DictList = list[ADict]
