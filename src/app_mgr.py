import logging
import sys

from src.input import InstrParser
from src.input.const import Cmd
lazy from src.evaluating import CmdExecutor, InstrEvaler
lazy from src.input.instr import Instr
lazy from src.loading import Loader, LoaderKind, LoaderProvider
lazy from src.tui import Tui

# from cli.outer_cli import Modes, OuterCLI
# from context.context import Context
# from logic.conf.fcn import FCN
# from logic.db import GDM, LoginData
# from logic.sci import SCI
# from loop_mging.input_mgr import InputMgr
        # ...
        # self.outer_cli = OuterCLI()
        # self.input_mgr = InputMgr()
        # self.gdm: GDM = GDM(log)
        # self.fcn = FCN()
        # self.sci: SCI = SCI()
        # self.context = Context()


logger = logging.getLogger(__name__)


class AppMgr:
    def __init__(self, *, log = None) -> None:
        self.input_processor = InstrParser(is_tui=False)
        self._executor: InstrEvaler | None = None
        self._tui: Tui | None = None
        self._loader: Loader | None = None

    @property
    def executor(self) -> InstrEvaler:
        if self._executor is None:
            self._executor = InstrEvaler(
                input_processor=self.input_processor,
                cmd_executor=CmdExecutor(),
            )
        return self._executor

    @property
    def tui(self) -> Tui:
        if not self._tui:
            self._tui = Tui(
                input_handler=InstrEvaler(
                    input_processor=InstrParser(is_tui=True),
                    cmd_executor=CmdExecutor(),
                ),
            )
        return self._tui

    @property
    def loader(self) -> Loader:
        if self._loader is None:
            self._loader = LoaderProvider.get_for(LoaderKind.ALL)
        return self._loader  # pyright: ignore[reportReturnType]  # TODO: remove when support starts or LS is changed

    def run(self) -> None:
        instr: Instr = self.input_processor.parse_instruction()  # TODO: add a proper application context
        match instr.cmd:
            case Cmd.TUI:
                logger.debug('Starting TUI')
                self.tui.run()
            case Cmd(): print(self.executor.eval(instr), file=sys.stdout)
            case None if instr.error: print(instr.error.message, file=sys.stdout)
            case _: raise ValueError(f'Unrecognized command: {instr.cmd}')
