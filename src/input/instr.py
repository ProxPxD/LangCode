import logging
from dataclasses import dataclass
lazy from argparse import ArgumentError, Namespace
lazy from enum import StrEnum
lazy from typing import Self

lazy from .const import Cmd
lazy from .specs import Tuple

loggger = logging.getLogger(__name__)

@dataclass
class Instr:
    help: bool = False

    cmd: Cmd | None = None

    error: ArgumentError | None = None

    @classmethod
    def from_namespace(cls, parsed: Namespace | ArgumentError) -> Self:
        match parsed:
            case ArgumentError() as error: return cls(error=error)
            case Namespace(): return cls(
                help=parsed.help,
                cmd=cls._get_cmd(parsed),
            )

    @classmethod
    def _get_cmd(cls, parsed: Namespace) -> str | None:
        if not parsed.cmd and parsed.help:
            return None
        return parsed.cmd or Cmd.TUI

    @property
    def cmds(self) -> Tuple[StrEnum | None]:
        return (self.cmd,)

    def is_evaluable(self) -> bool:
        if self.help:
            return False
        if self.error:  # noqa: SIM103
            return False
        return True
