import logging
from argparse import ArgumentError

from textual import on
from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input
from textual_widgets import VerticalSplitter
lazy from rich.console import RenderableType

from src.input import Cmd
from src.processing import Processor
from src.tui import css
lazy from src.input import Instr

from .const import WidgetClass, WidgetID
from .display_panel import DisplayPanel
from .main_column import MainColumn, Terminal
from .view_panel import ViewPanel

logger = logging.getLogger(__name__)

class Tui(App):
    CSS = css.TUI_CSS

    BINDINGS = [  # noqa: RUF012
        ("ctrl+c", "quit", "Quit"),
    ]

    def __init__(self, processor: Processor) -> None:
        super().__init__()
        self.processor = processor

    def compose(self) -> ComposeResult:
        with Horizontal(id='main'):
            yield ViewPanel()
            yield VerticalSplitter(classes=WidgetClass.SPLITTER)
            yield MainColumn(parser=self.processor.instr_parser.parser_tree.parser)
            yield VerticalSplitter(classes=WidgetClass.SPLITTER)
            yield DisplayPanel()

    def on_mount(self) -> None:
        self.terminal: Terminal = self.query_one(f'#{WidgetID.TERMINAL}', Terminal)
        self.query_one(f'#{WidgetID.CMD_INPUT}', Input).focus()

    @on(Input.Changed)
    def handle_input_changed(self, event: Input.Changed) -> None:
        logger.debug(f'Key pressed: {event}')

    def on_input_submitted(self, event: Input.Submitted) -> None:
        command = event.value.strip()
        event.input.value = ''
        if not command:
            return

        logger.debug(f'Command submitted: {command}')
        instr: Instr = self.processor.parse_instr(command)
        output: RenderableType | None = self.processor.format_save(instr)
        try:
            match instr, output:
                case Instr(help=True), _: self.terminal.print(output)
                case Instr(cmd=Cmd.CLEAR), _: self.terminal.clear()
                case Instr(cmd=Cmd.EXIT), _: self.exit()
                case Instr(error=ArgumentError() as error), _: self.terminal.print(error.message)
                case _: raise NotImplementedError
        finally:
            logger.debug(f'Finished handling: {command}')


