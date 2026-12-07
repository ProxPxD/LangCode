import logging
lazy from typing import Any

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
        return NotImplemented
