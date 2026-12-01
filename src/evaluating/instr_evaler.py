from typing import Any

from rich.text import Text as RichText

lazy from src.design import formatting
lazy from src.input import ArgsLike, Instr

type Evaluable = ArgsLike | Instr
type Evaled = Any

class InstrEvaler:
    def __init__(self) -> None:
        pass

    def eval(self, instr: Instr) -> Evaled:
        if instr.error:
            main, descr = instr.error.message.split(': ', 1)
            return RichText.from_markup(f'[{formatting.Output.MAIN_ISSUE}]{main}[/]: {descr}')
        return NotImplemented
