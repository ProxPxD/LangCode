lazy from src.db.conf import RepoConf

lazy from .const import Queries


class GraphDBSpecifier:
    @classmethod
    def prepare_create_repo_data(cls, repo: RepoConf) -> str:
        return Queries.CREATE_REPO.format(
            id=repo.id,
            label=repo.label,
            read_only=str(repo.read_only).lower(),
            ruleset='owl2-rl',
            check_for_inconsistencies=True,
        )

