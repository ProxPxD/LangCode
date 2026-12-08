from enum import StrEnum, auto

lazy from shared.settings import AppSettings, Cast


class Env(StrEnum):
    # Paths
    LC_CONF_DIR = auto()
    LC_LANG_CONF_DIR = auto()
    LC_APP_CONF_FILE = auto()
    # DB
    LC_DB_USER = auto()
    LC_DB_PASSWORD = auto()
    LC_DB_URI = auto()

    def resolve[T](self, cast: Cast[T] = None, settings: AppSettings = None) -> T:
        settings = settings or AppSettings()
        return settings.get(self, cast)  # pyright: ignore[reportReturnType]
