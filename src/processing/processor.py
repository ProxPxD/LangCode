from typing import Any

from rich.console import RenderableType

lazy from src.evaluating import Evaled, Evaluable, InstrEvaler
lazy from src.formatting.formatter import Formattable, Formatter
lazy from src.input.instr import Instr
lazy from src.input.instr_parser import ArgsLike, InstrParser


class Processor:
    def __init__(self, *,
            instr_parser: InstrParser,
            instr_evaler: InstrEvaler,
            formatter: Formatter,
        ) -> None:
        self.instr_parser: InstrParser = instr_parser
        self.evaler: InstrEvaler = instr_evaler
        self.formatter: Formatter = formatter

    def _ensure_instr(self, data: Evaluable) -> Instr:
        if isinstance(data, (str, list)):
            data = self.parse_instr(data)
        return data

    def _ensure_evaled(self, data: Evaluable | Evaled) -> Evaled:
        if isinstance(data, Evaluable):
            data = self.eval(data)
        return data

    def parse_instr(self, args: ArgsLike) -> Instr:
        return self.instr_parser.parse(args)

    def eval(self, evaluable: Evaluable) -> Any:
        instr = self._ensure_instr(evaluable)
        return self.evaler.eval(instr)

    def format(self, to_format: Formattable) -> RenderableType:
        return self.formatter.format(to_format)

    def format_save(self, to_format: Formattable) -> RenderableType | None:
        try:
            return self.format(to_format)
        except NotImplementedError:
            return None

    def process(self, data: Evaluable) -> RenderableType:
        instr = self._ensure_instr(data)
        item: Instr | Evaled | RenderableType = instr
        if instr.is_evaluable():
            item = self.evaler.eval(instr)
        item = self.format(item)
        return item

