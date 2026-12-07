from enum import StrEnum, auto


class Env(StrEnum):
    # Paths
    LC_CONF_DIR = auto()
    LC_LANG_CONF_DIR = auto()
    LC_APP_CONF_FILE = auto()
    # DB
    LC_DB_USER = auto()
    LC_DB_PASSWORD = auto()
    LC_DB_URI = auto()
    LC_
