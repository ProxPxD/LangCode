lazy from collections.abc import Iterator
lazy from typing import Annotated, Self
lazy from urllib.parse import urlsplit

from pydantic import BaseModel, BeforeValidator, ConfigDict, SecretStr, ValidationError
from pydantic.fields import Field
lazy from slugify import slugify

lazy from shared.envs import Env
lazy from shared.settings import AppSettings


class Auth(BaseModel):
    user: str
    password: SecretStr

    def as_tuple(self) -> tuple[str, str]:
        return (self.user, self.password.get_secret_value())

    def __iter__(self) -> Iterator[str]:
        yield from self.as_tuple()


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


class RepoConf(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: Annotated[str, BeforeValidator(slugify)]
    label: str = ''
    read_only: bool = False

class DBConf(BaseModel):
    conn_params: ConnParams
    auth: Auth

    @property
    def endpoint(self) -> str:
        return f'{self.conn_params.uri}/repositories/{self.repo.id}'

    @property
    def query_endpoint(self) -> str:
        return self.endpoint

    @property
    def update_endpoint(self) -> str:
        return f'{self.endpoint}/statements'

    @classmethod
    def from_settings(cls, settings: AppSettings) -> Self:
        return cls(
            conn_params=ConnParams.from_uri(settings.get(Env.LC_DB_URI)),
            auth=Auth(
                user=settings.get(Env.LC_DB_USER),
                password=settings.get(Env.LC_DB_PASSWORD),
            ),
        )

