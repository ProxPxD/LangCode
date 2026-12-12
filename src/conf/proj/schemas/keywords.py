from enum import Enum

from pydantic import AliasChoices

from .consts import C, Const


class Keyword(AliasChoices):
    def __init__(self, main: Const, *aliases: Const) -> None:
        super().__init__(main, *aliases)

    @property
    def main(self) -> Const:
        return Const(self.choices[0])

    def __contains__(self, val: object) -> bool:
        return val in self.choices


class Meta:
    PROJ = Keyword(C.PROJ)
    LANG = Keyword(C.LANG)

class Structant:
    SOURCE = Keyword(C.SOURCE, C.SRC, C.ARG, C.PARAMS, C.PARAM, C.ARGS)
    OBJECT = Keyword(C.OBJECT, C.OBJ, C.DEF, C.DEFINE)
    TARGET = Keyword(C.TARGET, C.TRG, C.RES, C.RESULT, C.RETURN, C.OUT)

class Source:
    NAMES = Keyword(C.NAMES, C.NAME)

