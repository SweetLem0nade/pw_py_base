"""
One downside of using decorators is that they don't play nice with type checkers by default.
In `decorator_functools_wrap.py`, the typing system thinks the signature of `count_prime_numbers` is:
> Callable[..., Any]
However, we can help the type checker out by using some generics available in the typing library:
- [TypeVar](https://docs.python.org/3/library/typing.html#typing.TypeVar)
- [ParamSpec](https://docs.python.org/3/library/typing.html#typing.ParamSpec)
ParamSpec is available since 3.10, but is also available in the `typing-extensions` library.
This also helps check to make sure that your original signature doesn't change.
The type checker wouldn't raise a warning.
"""

import functools
import sys
from time import perf_counter
from typing import Callable, ParamSpec, TypeVar

from loguru import logger

logger.remove()
logger.add(sys.stdout, format='{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}', level='INFO')
logger.add(sys.stderr, colorize=True, format='<b>{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}</b>', level='ERROR')

# First, create the generic types
# TypeVar represents a single value
WrappedReturn = TypeVar('WrappedReturn')
# ParamSpec represents args and kwargs of a function signature
WrappedParams = ParamSpec('WrappedParams')


# Change the decorator definitions to reflect the generic types
def with_logging(func: Callable[WrappedParams, WrappedReturn]) -> Callable[WrappedParams, WrappedReturn]:
    @functools.wraps(func)
    # Assign generic types to the args and kwargs
    def wrapper(*args: WrappedParams.args, **kwargs: WrappedParams.kwargs) -> WrappedReturn:
        start_time = perf_counter()
        logger.info(f'Executing {func.__name__}')
        value = func(*args, **kwargs)
        end_time = perf_counter()
        run_time = end_time - start_time
        logger.info(f'Completed {func.__name__} in {run_time:.2f} seconds')
        return value

    return wrapper
