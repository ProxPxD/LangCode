from enum import StrEnum, auto

lazy from rdflib.contrib.graphdb.client import GraphDBClient
lazy from rdflib.contrib.rdf4j.client import RDF4JClient

lazy from .conf import DBConf
lazy from .db_mgr import _INIT_TOKEN, DBMgr
lazy from .specifiers.graphdb.specifier import GraphDBSpecifier
lazy from .specifiers.protocol import DBSpecifier


class DBKind(StrEnum):
    GraphDB = auto()

    @property
    def components(self) -> tuple[type[RDF4JClient], type[DBSpecifier]]:
        match self:
            case DBKind.GraphDB: return GraphDBClient, GraphDBSpecifier

    def get_db_mgr(self, conf: DBConf) -> DBMgr:
        client_type, specifier = self.components
        client = client_type(conf.conn_params.uri, tuple(conf.auth))
        return DBMgr(client=client, specifier=specifier, token=_INIT_TOKEN)

    def __call__(self, conf: DBConf) -> DBMgr:
        return self.get_db_mgr(conf)
