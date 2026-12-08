from functools import lru_cache

lazy from rdflib.contrib.rdf4j.client import RDF4JClient, Repository
lazy from rdflib.contrib.rdf4j.exceptions import RepositoryAlreadyExistsError, RepositoryNotFoundError

lazy from db.kinds import DBKind
lazy from db.repo_conf import RepoConf

lazy from .specifiers import DBSpecifier

_INIT_TOKEN = sentinel('_INIT_TOKEN')

class DBMgr:
    def __init__(self, *,
            client: RDF4JClient,
            specifier: type[DBSpecifier],
            token: sentinel,
        ) -> None:
        if token is not _INIT_TOKEN:
            raise TypeError(f'To initialize {DBMgr.__name__}, use {DBKind.__name__}')
        self.client: RDF4JClient = client
        self.specifier: type[DBSpecifier] = specifier

    def create_repo(self, repo_conf: RepoConf) -> Repository:
        data = self.specifier.prepare_create_repo_data(repo_conf)
        return self.client.repositories.create(repo_conf.id, data)

    @lru_cache(maxsize=1)
    def get_repo(self, repo_conf: RepoConf) -> Repository:
        return self.client.repositories.get(repo_conf.id)

    def get_repo_safe(self, repo_conf: RepoConf) -> Repository | None:
        try:
            return self.get_repo(repo_conf)
        except (RepositoryAlreadyExistsError, RepositoryNotFoundError):
            return None

    def is_repo_created(self, repo_conf: RepoConf) -> bool:
        return bool(self.get_repo_safe(repo_conf))

    def ensure_repo_created(self, repo_conf: RepoConf) -> Repository:
        if repo := self.get_repo_safe(repo_conf):
            return repo
        return self.create_repo(repo_conf)

    def init(self) -> None:
        ...
