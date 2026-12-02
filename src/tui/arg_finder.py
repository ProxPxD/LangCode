import logging
from copy import deepcopy
lazy from argparse import ArgumentParser

from argcomplete.finders import ExclusiveCompletionFinder
from textual_autocomplete import DropdownItem, TargetState

logger = logging.getLogger(__name__)

class ArgFinder:
    def __init__(self, parser: ArgumentParser) -> None:
        self.finder = ExclusiveCompletionFinder(deepcopy(parser))

    def get_candidates(self, source: TargetState | str) -> list[DropdownItem]:
        match source:
            case str(): text = source
            case TargetState(): text = source.text[:source.cursor_position]
        candidates = []
        state = 0
        while (candidate := self.finder.rl_complete(text, state)) is not None:
            candidates.append(DropdownItem(candidate))
            state += 1
        return candidates
