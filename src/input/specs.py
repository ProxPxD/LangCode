from ast import ParamSpec
from dataclasses import dataclass, field
from enum import StrEnum, auto
lazy from collections.abc import Callable, Sequence
lazy from typing import Any

from .const import Cmd

type Tuple[T] = tuple[T, ...]

UNSET = sentinel('UNSET')


class ParserMode(StrEnum):
    TUI = auto()
    CLI = auto()


@dataclass(frozen=True)
class ArgSpec:
    flags: Tuple[str] | str
    type:  Callable[[str], Any] | UNSET = UNSET
    dest: str | UNSET = UNSET
    action: str | UNSET = UNSET
    others: frozendict[str, Any] = field(default_factory=frozendict)

@dataclass(frozen=True)
class SubsKwargsSpec:
    dest: str
    required: bool | UNSET = UNSET
    others: frozendict[str, Any] = field(default_factory=frozendict)

@dataclass(frozen=True)
class ParserSpec:
    name: str | None = None
    aliases: Sequence[str] = field(default_factory=tuple)
    help: str | UNSET = UNSET
    exit_on_error: bool = False
    others: frozendict[str, Any] = field(default_factory=frozendict)

    args: Tuple[ArgSpec] = ()
    subs_kwargs: SubsKwargsSpec | None = None
    subs: Tuple[ParserSpec] = ()

    disable_for: frozenset[ParserMode] = field(default_factory=frozenset)
    add_help: bool = True

    def __post_init__(self) -> None:
        disable_for = {self.disable_for} if isinstance(self.disable_for, ParserMode) else self.disable_for
        object.__setattr__(self, 'disable_for', frozenset(disable_for))

HELP = ArgSpec(('--help', '-h'), action='store_true', dest='help')

CLI = ParserSpec(
    args=(
        # ArgSpec(['--help', '-h'], action='store_true'),
    ),
    subs_kwargs=SubsKwargsSpec(dest='cmd', required=False),
    subs=(
        ParserSpec(
            name=Cmd.TUI,
            disable_for=ParserMode.TUI,
        ),
        ParserSpec(
            name=Cmd.LOAD,
            args=(
                ArgSpec('file', type=str),
            ),
        ),
        ParserSpec(
            name=Cmd.EXIT,
            aliases=(Cmd.QUIT,),
            disable_for=ParserMode.CLI,
        ),
        ParserSpec(
            name=Cmd.CLEAR,
            disable_for=ParserMode.CLI,
        ),
        ParamSpec(
            name=Cmd.INIT,
        ),
    ),
)

# c (start/run/tui)?

# c (query) <query>

# c <CMDS>:
# {query}
## ASK:       get conjugation hablar
## ADD/MOD:   set '1st-Person-Sg' in 'hablar' to 'hablo'
## ...
# {working}
## LOAD-INIT
## BIND
## EXPORT;
## ...

__all__ = [  # pyright: ignore[reportUnsupportedDunderAll]  # noqa: PLE0604
    'CLI',
    ArgSpec.__name__,
    SubsKwargsSpec.__name__,
    ParserSpec.__name__,
    UNSET.__name__,
]
