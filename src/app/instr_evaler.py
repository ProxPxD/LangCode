import logging
lazy from typing import Any

from input.const import Cmd
from shared.logs import postlog
lazy from db.mgr import DBMgr
lazy from input import ArgsLike, Instr

type Evaluable = ArgsLike | Instr
type Evaled = Any

logger = logging.getLogger(__name__)

class InstrEvaler:
    def __init__(self, db_mgr: DBMgr) -> None:
        self.db_mgr: DBMgr = db_mgr

    @postlog(logger, 'Evaled: {result}')
    def eval(self, instr: Instr) -> Evaled:
        match instr:
            case Instr(cmd=Cmd.INIT): self.db_mgr.init() # TODO: last think how to join settings, context and evaler
            case _: return NotImplemented
        return None
