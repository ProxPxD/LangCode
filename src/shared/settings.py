import os
lazy from collections.abc import Callable, MutableMapping
lazy from pathlib import Path
lazy from typing import Any

lazy import platformdirs

lazy from .envs import EnvName

type Cast[T] = Callable[[Any], T]

class LangCodeEnvError(OSError): ...


class AppSettings:
    def __init__(self) -> None:
        self._envs: MutableMapping = os.environ

    # Validation

    def has(self, name: EnvName) -> bool:
        return bool(self._envs.get(name.value))

    # def validate(self) -> None:
    #     self._validate_paths()

    # def _validate_paths(self) -> None:
    #     is_conf_dir = self.has(EnvName.LC_CONF_DIR)
    #     is_all_conf_files = f.all(self.has, file_env_names := (EnvName.LC_APP_CONF_FILE, EnvName.LC_APP_CONF_FILE))
    #     if not is_conf_dir and not is_all_conf_files:
    #         raise LangCodeEnvError(f'Either {EnvName.LC_CONF_DIR} has to be specified or both: {file_env_names}')

    # Getting

    def _safe_get(self, env: EnvName) -> str | None:
        return self._envs.get(env.name)

    def _cast[T](self, val: Any, cast: Cast[T]) -> T:
        match cast:
            case _ if cast is Path: return cast(Path(val).expanduser().resolve())
            case _: return cast(val)

    def get[T](self, env: EnvName, cast: Cast[T]) -> T:
        if self.has(env):
            return self._cast(self._safe_get(env), cast)
        return self._resolve(env, cast)

    def _resolve[T](self, env: EnvName, cast: Cast[T]) -> T:
        match env:
            case EnvName.LC_CONF_DIR:
                resolved = platformdirs.user_config_path('langcode')
            case EnvName.LC_LANG_CONF_DIR:
                resolved = self.get(EnvName.LC_CONF_DIR, Path) / 'langs'
            case EnvName.LC_APP_CONF_FILE:
                resolved = self.get(EnvName.LC_CONF_DIR, Path) / 'app.conf'
            case _: raise ValueError(f'Cannot resolve {env}')
        return self._cast(resolved, cast)

