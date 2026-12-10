import logging
import re
from typing import Any, TypeGuard

from pydantic import BaseModel, model_validator
lazy from funcy_chain import Chain as C
lazy from typing_extensions import TypeForm
lazy import funcy as f


logger = logging.getLogger(__name__)

class IKeyAutoExpansion(BaseModel):
    expansion_seps = frozenset({'_', '.', '-'})
    _regex_seps = f"[({re.escape(''.join(expansion_seps))})]

    _seps_regex = re.compile(_regex_seps)
    _seps_at_end_regex = re.compile(f'{_regex_seps}$') # TODO: think whether to allow optional final numbers too?

    @classmethod
    def _split_by_expansion_seps(cls, key: str, maxsplit: int = 0) -> list[str]:
        return cls._seps_regex.split(key, maxsplit=maxsplit)


    @model_validator(mode='before')
    @classmethod
    def expand_keys(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data

        data = data.copy()
        for key in list(data):
            if cls._should_be_expanded(key):
                cls._expand_key(data, key)
        return data

    @classmethod
    def _should_be_expanded(cls, key: str) -> bool:
        return key not in cls.model_fields and not cls._seps_at_end_regex.search(key)

    @classmethod
    def _expand_key(cls, data: Any, key: str) -> None:
        final_value = data.pop(key)
        head, sep, rest = cls._split_by_expansion_seps(key, 1)
        curr_model: type[BaseModel] = cls
        curr_data =  data
        while rest:
            if head not in curr_model.model_fields:
                logger.debug(f'Found key "{key}" that neither it nor its head is in the model_fields of {curr_model.__class__.__name__}.')
                break
            if not cls._is_submodel(subannotation := curr_model.model_fields[head].annotation):
                break
            curr_model = subannotation
            curr_data = curr_data.setdefault(head, {})
            head, sep, rest = cls._split_by_expansion_seps(key, 1)
        final_key = sep.join(filter(bool, (head, rest)))
        curr_data[final_key] = final_value

    @classmethod
    def _is_submodel(cls, annotation: TypeForm[Any] | None) -> TypeGuard[type[BaseModel]]:
        return isinstance(annotation, type) and issubclass(annotation, BaseModel)
