from enum import StrEnum, auto
lazy import json
lazy import tomllib
lazy from configparser import ConfigParser

lazy import pydash as _
lazy import yaml

from .abstract_loaders import DirLoader, FileLoader
lazy from .loader_protocol import Loader


class LoaderKind(StrEnum):
    ALL = auto()
    YAML = auto()
    JSON = auto()
    TOML = auto()
    INI = auto()

# ruff: noqa: PLW0108
FILE_LOADERS = {
    LoaderKind.YAML: FileLoader(lambda f: yaml.safe_load(f), ('.yaml', '.yml')),
    LoaderKind.JSON: FileLoader(lambda f: json.load(f), '.json'),
    LoaderKind.TOML: FileLoader(lambda f: tomllib.load(f), '.toml'),
    LoaderKind.INI: FileLoader(lambda f: ConfigParser().read(str(f)), '.ini'),
}


class LoaderProvider:
    @classmethod
    def get_for(cls, *kinds: LoaderKind) -> Loader:
        kinds: set
        if LoaderKind.ALL in kinds:
            kinds = set(LoaderKind) - {LoaderKind.ALL}
        kinds = set(kinds)
        if None in (loaders := _.at(FILE_LOADERS, *kinds)):
            raise NotImplementedError(f'One of the following loader kinds has no implementation: {kinds}')
        return DirLoader(*loaders)
