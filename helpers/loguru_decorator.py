import functools
import sys
from collections.abc import Callable
from time import perf_counter
from typing import ParamSpec, TypeVar

from loguru import logger

logger.remove()
logger.add(sys.stdout, format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}", level="INFO")
logger.add(
    sys.stderr,
    colorize=True,
    format="<b>{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}</b>",
    level="ERROR",
)

WrappedReturn = TypeVar("WrappedReturn")
WrappedParams = ParamSpec("WrappedParams")


def with_logging(
    func: Callable[WrappedParams, WrappedReturn],
) -> Callable[WrappedParams, WrappedReturn]:
    @functools.wraps(func)
    def wrapper(*args: WrappedParams.args, **kwargs: WrappedParams.kwargs) -> WrappedReturn:
        start_time = perf_counter()
        logger.info(f"Выполнение {func.__name__}")
        value = func(*args, **kwargs)
        end_time = perf_counter()
        run_time = end_time - start_time
        logger.info(f"Завершено  {func.__name__} за {run_time:.2f} сек")
        return value

    return wrapper
