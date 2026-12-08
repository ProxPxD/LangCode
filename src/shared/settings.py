import os
from functools import lru_cache
from typing import overload
lazy from collections.abc import Callable, MutableMapping
lazy from pathlib import Path
lazy from typing import Any, Self

lazy import platformdirs

lazy from .envs import Env

type Cast[T] = Callable[..., T]

class LangCodeEnvError(OSError): ...


class AppSettings:
    _instance: Self | None = None

    def __init__(self) -> None:
        self._envs: MutableMapping = os.environ

    def __new__(cls) -> Self:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def has(self, name: Env) -> bool:
        return self._envs.get(name.value) is None

    def _safe_get(self, env: Env) -> str | None:
        return self._envs.get(env.name)

    def _cast[T](self, val: Any, cast: Cast[T]) -> T:
        match cast:
            case _ if cast is Path: return cast(Path(val).expanduser().resolve())
            case _: return cast(val)

    @overload
    def get(self, env: Env, cast: None = None) -> str: ...
    @overload
    def get[T](self, env: Env, cast: Cast[T] ) -> T: ...

    def get[T](self, env: Env, cast: Cast[T] | None = None) -> T:
        cast = cast or str  # pyright: ignore[reportAssignmentType]
        if self.has(env):
            return self._cast(self._safe_get(env), cast)
        return self._resolve(env, cast)

    @lru_cache(maxsize=2)
    def _resolve[T](self, env: Env, cast: Cast[T]) -> T:  # noqa: C901
        match env:
            case Env.LC_CONF_DIR:
                resolved = platformdirs.user_config_path('langcode')
            case Env.LC_LANG_CONF_DIR:
                resolved = self.get(Env.LC_CONF_DIR, Path) / 'langs'
            case Env.LC_APP_CONF_FILE:
                resolved = self.get(Env.LC_CONF_DIR, Path) / 'app.conf'
            case Env.LC_DB_USER:
                resolved = 'admin'
            case Env.LC_DB_PASSWORD:
                resolved = ''
            case Env.LC_DB_URI:
                resolved = 'http://localhost:7200'
            case _: raise ValueError(f'Cannot resolve env: {env}')
        return self._cast(resolved, cast)

