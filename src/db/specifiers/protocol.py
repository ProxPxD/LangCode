from typing import Protocol

lazy from src.db.conf import Repo


class DBSpecifier(Protocol):
    @classmethod
    def prepare_create_repo_data(cls, repo: Repo) -> str: ...
