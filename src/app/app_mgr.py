import logging
import sys

from input import Cmd, InstrParser
lazy from conf.loading import Loader, LoaderKind, LoaderProvider
lazy from db.conf import DBConf
lazy from db.kinds import DBKind
lazy from input.instr import Instr
lazy from shared.settings import AppSettings
lazy from tui import Tui

lazy from .formatter import Formatter
lazy from .instr_evaler import InstrEvaler
lazy from .processor import Processor

logger = logging.getLogger(__name__)


class AppMgr:
    def __init__(self, *, settings: AppSettings) -> None:
        self.settings = settings
        self.instr_parser = InstrParser(is_tui=False)
        self._processor: Processor | None
        self._evaler: InstrEvaler | None = None
        self._formatter: Formatter | None = None
        self._tui: Tui | None = None
        self._loader: Loader | None = None

    @property
    def evaler(self) -> InstrEvaler:
        if self._evaler is None:
            self._evaler = InstrEvaler(db_mgr=DBKind.GraphDB(conf=DBConf.from_settings(self.settings)))
        return self._evaler

    @property
    def processor(self) -> Processor:
        if self._processor is None:
            self._processor = Processor(
                instr_parser=self.instr_parser,
                instr_evaler=self.evaler,
                formatter=Formatter(parser_tree=self.instr_parser.parser_tree),
            )
        return self._processor

    @property
    def tui(self) -> Tui:
        if not self._tui:
            self._tui = Tui(
                processor=Processor(
                    instr_parser=(tui_instr_parser := InstrParser(is_tui=True)),
                    instr_evaler=self.evaler,
                    formatter=Formatter(parser_tree=tui_instr_parser.parser_tree),
                ),
            )
        return self._tui

    @property
    def loader(self) -> Loader:
        if self._loader is None:
            self._loader = LoaderProvider.get_for(LoaderKind.ALL)
        return self._loader  # pyright: ignore[reportReturnType]  # TODO: remove when support starts or LS is changed

    def run(self) -> None:
        instr: Instr = self.instr_parser.parse()  # TODO: add a proper application context
        match instr.cmd:
            case Cmd.TUI:
                logger.debug('Starting TUI')
                self.tui.run()
            case Cmd(): print(self.processor.process(instr), file=sys.stdout)
            case None if instr.error: print(instr.error.message, file=sys.stdout)
            case _: raise ValueError(f'Unrecognized command: {instr.cmd}')
