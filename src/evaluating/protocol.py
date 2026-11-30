from typing import Any, Protocol


class Evaluator(Protocol):
    def eval(self, instruction) -> Any: ...
