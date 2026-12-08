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
    PROJ_NAME = Keyword(C.PROJ_NAME)
    LANG_NAME = Keyword(C.LANG_NAME)
