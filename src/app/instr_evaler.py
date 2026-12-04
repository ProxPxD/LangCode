import logging
lazy from typing import Any

from src.applogs.decorators import postlog
lazy from src.input import ArgsLike, Instr

type Evaluable = ArgsLike | Instr
type Evaled = Any

logger = logging.getLogger(__name__)

class InstrEvaler:
    def __init__(self) -> None:
        pass

    @postlog(logger, 'Evaled: {result}')
    def eval(self, instr: Instr) -> Evaled:
        return NotImplemented
