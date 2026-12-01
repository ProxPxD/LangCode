import logging
from argparse import ArgumentError

lazy from rich.console import RenderableType
lazy from rich.text import Text as RichText

from src.app_logs.decorators import circumlog, prelog
lazy from src.design import formatting
lazy from src.input import Instr, ParserTree

type Formattable = Instr

logger = logging.getLogger(__name__)

class Formatter:
    def __init__(self, *, parser_tree: ParserTree) -> None:
        self.parser_tree = parser_tree

    @circumlog(logger, 'Formatting: {1}', 'Formatted: {result}')
    def format(self, to_format: Formattable) -> RenderableType:
        match to_format:
            case Instr(help=True): return self.format_help(to_format)
            case Instr(error=ArgumentError()): return self.format_error(to_format)
            case _: raise NotImplementedError

    @prelog(logger, 'Formatting to help')
    def format_help(self, instr: Instr) -> RenderableType:
        return self.parser_tree.search_for_parser(instr.cmds).parser.format_help()

    @prelog(logger, 'Formatting to error')
    def format_error(self, instr: Instr) -> RenderableType:
        assert type(instr.error) is ArgumentError

        main, descr = instr.error.message.split(': ', 1)
        return RichText.from_markup(f'[{formatting.Output.MAIN_ISSUE}]{main}[/]: {descr}')

