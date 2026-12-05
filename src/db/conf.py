import re
lazy from collections.abc import Iterator
lazy from typing import Annotated, Self
lazy from urllib.parse import urlsplit

from pydantic import BaseModel, BeforeValidator, SecretStr, ValidationError
from pydantic.fields import Field
lazy from slugify import slugify

uri_pattern: re.Pattern = re.compile(r'(?P<protocol>[^:]+)://(?P<host>[^:]+):(?P<port>\d{1,5})')


class Auth(BaseModel):
    user: str
    password: SecretStr

    def __iter__(self) -> Iterator[str]:
        yield self.user
        yield self.password.get_secret_value()


class ConnParams(BaseModel):
    protocol: str
    host: str
    port: int = Field(gt=0, le=65535)

    @property
    def uri(self) -> str:
        return f'{self.protocol}://{self.host}:{self.port}'

    @classmethod
    def from_uri(cls, uri: str) -> Self:
        parsed = urlsplit(uri)
        try:
            return cls(protocol=parsed.scheme, host=parsed.hostname, port=parsed.port)
        except ValidationError as ve:
             raise ValidationError(f'Wrong URI format provided. Expected: protocol, host and port; but got {uri}') from ve


class Repo(BaseModel):
    id: Annotated[str, BeforeValidator(slugify)]
    descr: str


class DBConf(BaseModel):
    conn_params: ConnParams
    auth: Auth
    repo: Repo

    @property
    def endpoint(self) -> str:
        return f'{self.conn_params.uri}/repositories/{self.repo.id}'

    @property
    def query_endpoint(self) -> str:
        return self.endpoint

    @property
    def update_endpoint(self) -> str:
        return f'{self.endpoint}/statements'

# db = DBConf(
#     auth=Auth(
#         user='user',#os.environ['TEST_DB_USER'],
#         password='password',#os.environ['TEST_DB_PASSWORD'],
#     ),
#     conn_params=ConnParams.from_uri('http://localhost:7020'),
#     repo=Repo(id='repo_name', descr='Repo Description'),
# )

# print(db)
