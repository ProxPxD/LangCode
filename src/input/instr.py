import logging
from dataclasses import dataclass
lazy from argparse import ArgumentError, Namespace
lazy from enum import StrEnum
lazy from typing import Self

from returns.result import Failure, Result, Success

lazy from .const import Cmd
lazy from .specs import Tuple

loggger = logging.getLogger(__name__)

@dataclass
class Instr:
    help: bool = False

    cmd: Cmd | None = None

    error: ArgumentError | None = None

    @classmethod
    def from_namespace(cls, result: Result[Namespace, ArgumentError]) -> Self:
        match result:
            case Failure(error): return cls(error=error)
            case Success(parsed): return cls(
                help=bool(parsed.help),
                cmd=cls._take_cmd(parsed),
            )
            case _: raise ValueError()

    @classmethod
    def _take_cmd(cls, parsed: Namespace) -> Cmd | None:
        match parsed.cmd:
            case None if parsed.help: return None
            case None: return Cmd.TUI
            case str(): return Cmd(parsed.cmd).to_standard()
            case _: raise ValueError(f'Unexpected cmd found: {parsed.cmd}')

    @property
    def cmds(self) -> Tuple[StrEnum | None]:
        return (self.cmd,)

    def is_evaluable(self) -> bool:
        if self.help:
            return False
        if self.error:  # noqa: SIM103
            return False
        return True
