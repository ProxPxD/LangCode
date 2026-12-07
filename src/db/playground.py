
from db.conf import Auth, ConnParams, DBConf, RepoConf
from db.db_mgr import DBMgr
from src.db.kinds import DBKind

db_conf = DBConf(
    auth=Auth(
        user='', #os.environ['TEST_DB_USER'],
        password='', #os.environ['TEST_DB_PASSWORD'],
    ),
    conn_params=ConnParams.from_uri('http://localhost:7020'),
    repo=RepoConf(id='test_repo_name', label='Repo Description'),
)

db_mgr: DBMgr = DBKind.GraphDB(db_conf)
repo = db_mgr.ensure_repo_created(db_conf.repo)
