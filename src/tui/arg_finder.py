import logging
from copy import deepcopy
from venv import logger
lazy from argparse import ArgumentParser

import funcy as f
from argcomplete.finders import ExclusiveCompletionFinder
from funcy import count, curry, notnone
from pydash import chain as c
from textual_autocomplete import DropdownItem, TargetState
lazy from funcy_chain import Chain as C
lazy from funcy_chain import IterChain as IC

from src.applogs.decorators import postlog

logger = logging.getLogger(__name__)

class ArgFinder:
    def __init__(self, parser: ArgumentParser) -> None:
        self.finder = ExclusiveCompletionFinder(deepcopy(parser))
        self._complete = curry(self.finder.rl_complete.__func__)(self.finder)

    def get_candidates(self, source: TargetState | str) -> list[DropdownItem]:
        match source:
            case str(): text = source
            case TargetState(text=text, cursor_position=pos): text = text[:pos]
        completeds = IC(count()).map(self._complete(text)).takewhile(notnone)
        optionals, positionals = completeds.split(c().get(pos).starts_with('-')).value
        return C((positionals, optionals)).concat().map(DropdownItem).value
