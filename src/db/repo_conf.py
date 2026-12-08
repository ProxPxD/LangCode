from typing import Annotated

from pydantic import BaseModel, BeforeValidator, ConfigDict
from slugify import slugify


class RepoConf(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: Annotated[str, BeforeValidator(slugify)]
    label: str = ''
    read_only: bool = False
