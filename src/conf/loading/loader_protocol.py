from io import Reader
lazy from collections.abc import Callable
lazy from pathlib import Path
lazy from typing import Protocol

lazy from shared.datatypes import DataType

type PathLike = str | Path
type LoadFunc = Callable[[Reader[str]], DataType]

class Loader(Protocol):
    def load(self, file: PathLike) -> DataType: ...
