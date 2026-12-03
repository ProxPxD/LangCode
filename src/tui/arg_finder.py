import logging
from copy import deepcopy
from functools import lru_cache
from venv import logger
lazy from argparse import ArgumentParser

from argcomplete.finders import ExclusiveCompletionFinder
from funcy import count, curry, notnone
from pydash import chain as c
from textual_autocomplete import DropdownItem, TargetState
lazy from funcy_chain import Chain as C
lazy from funcy_chain import IterChain as IC

logger = logging.getLogger(__name__)

class ArgFinder:
    def __init__(self, parser: ArgumentParser) -> None:
        self.finder = ExclusiveCompletionFinder(deepcopy(parser))
        self._complete = curry(self.finder.rl_complete.__func__)(self.finder)

    def get_candidates(self, source: TargetState) -> list[DropdownItem]:
        text, pos = source.text, source.cursor_position
        return self._get_candidates(text, pos)

    @lru_cache(maxsize=1)
    def _get_candidates(self, text: str, pos: int) -> list[DropdownItem]:
        completeds = IC(count()).map(self._complete(text[:pos])).takewhile(notnone)
        optionals, positionals = completeds.split(c().get(pos).starts_with('-')).value
        return C((positionals, optionals)).concat().map(DropdownItem).value

