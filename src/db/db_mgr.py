
lazy from rdflib.contrib.rdf4j.client import RDF4JClient, Repository

from src.db.kinds import DBKind

lazy from .conf import Repo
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

    def create_repo(self, repo: Repo) -> Repository:
        data = self.specifier.prepare_create_repo_data(repo)
        return self.client.repositories.create(repo.id, data)

