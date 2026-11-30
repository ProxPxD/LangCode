from src.input.instr import Instr
from src.input.parser_builder import ParserTree


class Formatter:
    def __init__(self, *, parser_tree: ParserTree) -> None:
        self.parser_tree = parser_tree

    def format_help(self, instr: Instr) -> str:
        curr_tree = self.parser_tree
        for cmd in filter(bool, instr.cmds):
            curr_tree = curr_tree.subparsers[cmd]
        return curr_tree.parser.format_help()



