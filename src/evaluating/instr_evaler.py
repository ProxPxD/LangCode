
from rich.console import RenderableType
from rich.text import Text as RichText

from src.design import formatting
lazy from src.input import ArgsLike, InstrParser, Instr

lazy from .cmd_executor import CmdExecutor

type Evaluable = ArgsLike | Instr


class InstrEvaler:
    def __init__(self) -> None:
        pass

    def _ensure_instruction(self, data: Evaluable) -> Instr:
        if isinstance(data, (str, list)):
            data = self.input_processor.process(data)
        return data

    def eval(self, instr: Instr) -> RenderableType:
        if instr.help:
            return self._return_help(instr)
        if instr.error:
            main, descr = instr.error.message.split(': ', 1)
            return RichText.from_markup(f'[{formatting.Output.MAIN_ISSUE}]{main}[/]: {descr}')
        return NotImplemented
