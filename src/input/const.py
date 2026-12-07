from __future__ import annotations

from enum import auto

from shared.enums import IKebabCaseStrEnum


class Cmd(IKebabCaseStrEnum):
    INIT = auto()
    TUI = auto()
    LOAD = auto()
    EXIT = auto()
    QUIT = auto()
    CLEAR = auto()

    def to_standard(self) -> Cmd:
        match self:
            case Cmd.QUIT: return Cmd.EXIT
            case _: return self
