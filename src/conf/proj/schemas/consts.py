from enum import StrEnum, auto


class Const(StrEnum):
    PROJ = auto()
    LANG = auto()

    # Structant
    STRUCTANT = auto()
    ## source
    SOURCE = auto()
    SRC = auto()
    ARGS = auto()
    ARG = auto()
    PARAM = auto()
    PARAMS = auto()
    NAME = auto()
    NAMES = auto()
    # object
    OBJECT = auto()
    OBJ = auto()
    DEF = auto()
    DEFINE = auto()
    # target
    TARGET = auto()
    TRG = auto()
    OUT = auto()
    RES = auto()
    RETURN = auto()
    RESULT = auto()
C = Const


