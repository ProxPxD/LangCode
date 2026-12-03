import logging
lazy from argparse import ArgumentParser

from funcy import iffy
from textual import events
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.widgets import Input, RichLog, Static
from textual_autocomplete import AutoComplete
from textual_widgets import HorizontalSplitter

from src.tui.arg_finder import ArgFinder

from .const import TextFormatting, TuiText, WidgetClass, WidgetID
from .history import CmdHistory

logger = logging.getLogger(__name__)

class CmdLine(Horizontal):
    DEFAULT_CSS = f'''
        #{WidgetID.CMD_PROMPT} {{
            height: 1fr;
            width: {len(TuiText.PROMPT)};
        }}

        #{WidgetID.CMD_INPUT} {{
            height: 1fr;
            width: 1fr;
        }}

        {AutoComplete.__name__} > OptionList {{
            width: 60;
            max-height: 7;
        }}
    '''

    def __init__(self, *, parser: ArgumentParser) -> None:
        super().__init__()
        self.arg_finder = ArgFinder(parser)

    def compose(self) -> ComposeResult:
        yield Static(TuiText.PROMPT, id=WidgetID.CMD_PROMPT)
        yield (text_input := Input(id=WidgetID.CMD_INPUT, compact=True))
        yield AutoComplete(
            text_input,
            candidates=self.arg_finder.get_candidates,
        )


class Terminal(Vertical):
    BINDINGS = [  # noqa: RUF012
        Binding('tab',    'show_or_accept_completions', 'Show completions',          priority=True),
        Binding('enter',  'complete_and_submit_input',  'Complete and Submit Input', priority=True),
        Binding('ctrl+c', 'clean_cmd_input',            'Clean Cmd Input'),
    ]

    DEFAULT_CSS = f'''
        #{WidgetID.CMD_LOG} {{
            border: none;
            background: $surface;
            padding: 0;
            height: 1fr;
        }}

        {CmdLine.__name__} {{
            border: none;
            background: $surface;
            padding: 0;
            height: 1;
            padding: 0;
            margin: 0;
        }}
    '''

    def __init__(self, *, parser: ArgumentParser) -> None:
        super().__init__(id=WidgetID.TERMINAL)
        self.cmd_history = CmdHistory()
        self.log_entries = []
        self.cmd_line = CmdLine(parser=parser)

    def compose(self) -> ComposeResult:
        yield RichLog(wrap=True, markup=True, id=WidgetID.CMD_LOG)
        yield self.cmd_line

    def _on_mount(self, event: events.Mount) -> None:
        self.cmd_log = self.query_one(f'#{WidgetID.CMD_LOG}', RichLog)
        self.cmd_input = self.query_one(f'#{WidgetID.CMD_INPUT}', Input)
        self.autocomplete = self.screen.query_one(AutoComplete)

    def set_cmd_line(self, to_set: str) -> None:
        self.cmd_input.value = to_set
        self.cmd_input.cursor_position = len(self.cmd_input.value)

    def action_show_or_accept_completions(self) -> None:
        signaler = self.cmd_input.message_signal
        match self.autocomplete.display:
            case True: signaler.publish(events.Key('tab', None))
            case False:
                if not self.cmd_input.value:
                    self.set_cmd_line(' ')
                signaler.publish(Input.Changed(self, self.cmd_input.value))

    async def action_complete_and_submit_input(self) -> None:
        self.cmd_input.call_after_refresh(self.cmd_input.action_submit)
        key: str = 'tab' if self.autocomplete.display else 'enter'
        self.cmd_input.message_signal.publish(events.Key(key, None))

    def action_clean_cmd_input(self) -> None:
        self.set_cmd_line('')

    def on_resize(self, event: events.Resize) -> None:
        self.cmd_log.clear()
        for entry in self.log_entries:
            self.cmd_log.write(entry)

    def on_input_submitted(self, event: Input.Submitted) -> None:
        command = event.value.strip()
        self.cmd_history.add(command)
        self.print(f'{TuiText.PROMPT} {command}')

    def print(self, text: str) -> None:
        self.log_entries.append(text)
        self.cmd_log.write(text)

    def clear(self) -> None:
        self.cmd_history.clear()
        self.log_entries.clear()
        self.cmd_log.clear()
        self._restore_command()

    def _on_click(self, event: events.Click) -> None:
        self.cmd_input.focus()

    def on_key(self, event: events.Key) -> None:
        if event.key in {'up', 'down'}:
            self.cmd_history.scroll(event)
            self._restore_command()
            event.prevent_default()
            event.stop()

    def _restore_command(self) -> None:
        self.set_cmd_line(self.cmd_history.get_curr())


class ContextPane(Vertical):
    def __init__(self) -> None:
        super().__init__(id=WidgetID.CONTEXT_PANE)

    def compose(self) -> ComposeResult:
        yield Static(
            f'[{TextFormatting.TITLE}]{TuiText.CONTEXT}[/]\n'
            'Ready.\n'
            '↑ / ↓ Navigate command history.'
        )


class MainColumn(Vertical):
    DEFAULT_CSS = f'''
        {Terminal.__name__} {{
            height: 5fr;
            border: none;
             /*border: round;*/
            padding: 0;
            background: $surface;
        }}

        {ContextPane.__name__} {{
            height: 1fr;
        }}
    '''

    def __init__(self, *, parser: ArgumentParser) -> None:
        super().__init__(
            id=WidgetID.MAIN_COLUMN,
            classes=WidgetClass.COLUMN,
        )
        self.terminal = Terminal(parser=parser)

    def compose(self) -> ComposeResult:
        yield Static(f'[{TextFormatting.TITLE}]{TuiText.MAIN}[/]', classes=WidgetClass.TITLE)
        yield self.terminal
        yield HorizontalSplitter(classes=WidgetClass.SPLITTER)
        yield ContextPane()
