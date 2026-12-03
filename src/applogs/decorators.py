import logging
from enum import StrEnum, auto
from functools import wraps
from inspect import Signature, signature
lazy from collections.abc import Callable
lazy from types import NoneType
lazy from typing import Literal, overload

type PreFormat[**P] = Callable[P, str]
type PostFormat[R] = Callable[[R], str]
type PreLog[**P] = str | PreFormat[P]
type PostLog[R] = str | PostFormat[R]
type AdLog = PreLog | PostLog


class LogSide(StrEnum):
    PRE = auto()
    POST = auto()


@overload
def normalize_adlog(ad: str | AdLog | None, log_side: Literal[LogSide.PRE]) -> PreFormat | None: ...
@overload
def normalize_adlog(ad: str | AdLog | None, log_side: Literal[LogSide.POST]) -> PostFormat | None: ...

def normalize_adlog(ad: str | AdLog | None, log_side: LogSide) -> AdLog | None:
    match ad:
        case _ if not isinstance(ad, str) or isinstance(ad, NoneType):
            return ad
        case str() if log_side is LogSide.PRE:
            return lambda *format_args, **format_kwargs: ad.format(*format_args, args=format_args, **format_kwargs)
        case str() if log_side is LogSide.POST:
            return lambda result: ad.format(result=result)
        case _:
            raise ValueError()


def circumlog[**P, R](
        logger: logging.Logger,
        *fstrings,
        pre: PreLog[P] | None = None,
        post: PostLog[R] | None = None,
    ) -> Callable[[Callable[P, R]], Callable[P, R]]:
    match len(fstrings):
        case 0: pass
        case 1: raise ValueError('Use keyword arguments or dedicated decorators to specify post- or prelog')
        case 2: pre, *_, post = fstrings
        case _: raise ValueError('Too much formattings passed to circumlog')

    pre_format: PreFormat | None = normalize_adlog(pre, LogSide.PRE)
    post_format: PostFormat | None = normalize_adlog(post, LogSide.POST)

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        sig: Signature | None = signature(func) if pre_format else None
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            if pre_format:
                bound = sig.bind(*args, **kwargs)  # pyright: ignore[reportOptionalMemberAccess]
                bound.apply_defaults()
                message = pre_format(*args, **bound.arguments)
                logger.debug(message)
            result = func(*args, **kwargs)
            if post_format:
                message = post_format(result)
                logger.debug(message)
            return result
        return wrapper
    return decorator


def prelog[**P, R](
    logger: logging.Logger,
    message: PreLog[P] = 'args={args}',
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    return circumlog(logger, pre=message)


def postlog[**P, R](
    logger: logging.Logger,
    message: PostLog[R] = '{result}',
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    return circumlog(logger, post=message)
