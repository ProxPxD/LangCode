from db.conf import Auth, ConnParams, DBConf
from db.kinds import DBKind
from db.mgr import DBMgr
from db.repo_conf import RepoConf

db_conf = DBConf(
    auth=Auth(
        user='', #os.environ['TEST_DB_USER'],
        password='', #os.environ['TEST_DB_PASSWORD'],
    ),
    conn_params=ConnParams.from_uri('http://localhost:7020'),
)

db_mgr: DBMgr = DBKind.GraphDB(db_conf)
repo = db_mgr.ensure_repo_created(RepoConf(id='test-repo'))

pass
