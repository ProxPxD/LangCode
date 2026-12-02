import logging
from copy import deepcopy
lazy from argparse import ArgumentParser

from argcomplete.finders import ExclusiveCompletionFinder
from funcy import count, curry, notnone
from textual_autocomplete import DropdownItem, TargetState
lazy from funcy_chain import IterChain as IC

logger = logging.getLogger(__name__)


class ArgFinder:
    def __init__(self, parser: ArgumentParser) -> None:
        self.finder = ExclusiveCompletionFinder(deepcopy(parser))
        self._find = curry(self.finder.rl_complete.__func__)(self.finder)

    def get_candidates(self, source: TargetState | str) -> list[DropdownItem]:
        match source:
            case str(): text = source
            case TargetState(): text = source.text[:source.cursor_position]
        return IC(count()).map(self._find(text)).takewhile(notnone).map(DropdownItem).value
