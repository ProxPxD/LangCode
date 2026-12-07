from typing import Protocol

lazy from src.db.conf import RepoConf


class DBSpecifier(Protocol):
    @classmethod
    def prepare_create_repo_data(cls, repo: RepoConf) -> str: ...
