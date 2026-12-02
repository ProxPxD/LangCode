import logging
import shlex
import sys
lazy from argparse import ArgumentError, Namespace

from placeholder import _
from pydash import chain as c
from returns.result import Failure, Result, Success

from src.input import parser_utils

from .parser_builder import ParserBuilder, ParserTree
lazy from .instr import Instr

type ArgsLike = list[str] | str

logger = logging.getLogger(__name__)

class InstrParser:
    def __init__(self, *, is_tui: bool) -> None:
        self.parser_tree: ParserTree = ParserBuilder.build(is_tui=is_tui)

    def parse(self, args: ArgsLike | None = None) -> Instr:
        args: list[str] = self._norm_args(args);    logger.debug(f'Normalized args: {args}')
        parsed: Result = self._parse(args);         logger.debug(f'Parsed: {parsed}')
        instr = Instr.from_namespace(parsed);       logger.debug(f'Instr: {instr}')
        return instr

    @classmethod
    def _norm_args(cls, args: ArgsLike | None) -> list[str]:
        args = _.default_to(args, sys.argv[1:])
        args = _.apply_if(args, shlex.split, _.is_string)
        args = _.flat_map(args, c().split('\xa0'))
        return args  # pyright: ignore[reportReturnType]

    def _parse(self, args: list[str]) -> Result[Namespace, ArgumentError]:
        try:
            return Success(self.parser_tree.parser.parse_args(args))
        except ArgumentError as arg_error_1:
            failure_1 = Failure(arg_error_1)
        try:
            with parser_utils.without_required(self.parser_tree.parser) as parser:
                parsed = parser.parse_args(args)
        except ArgumentError as arg_error_2:
            return Failure(arg_error_2)
        else:
            match parsed.help:
                case True: return Success(parsed)
                case _: return failure_1


