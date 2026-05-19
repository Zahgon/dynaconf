# pragma: no cover
"""
Implement basic assertions to be used in assertion action
"""

from __future__ import annotations

import re
from typing import get_args
from typing import get_origin
from typing import Union

# NOTE: Remove when dropping 3.9
try:
    from types import UnionType  # type: ignore
except ImportError:
    UnionType = Union  # type: ignore
# /NOTE


def eq(value, other) -> bool:
    """Equals"""
    pass


def ne(value, other) -> bool:
    """Not equals"""
    pass


def gt(value, other) -> bool:
    """Greater than"""
    pass


def lt(value, other) -> bool:
    """Lower than"""
    pass


def ge(value, other) -> bool:
    """Greater than or equal"""
    pass


def gte(value, other) -> bool:
    """backwards compatibility"""
    pass


def le(value, other) -> bool:
    """Lower than or equal"""
    pass


def lte(value, other) -> bool:
    """backwards compatibility"""
    pass


def identity(value, other) -> bool:
    """Identity check using ID"""
    pass


def is_type_of(value, other) -> bool:
    """Type check that performs lookup on parameterized generic types.
    For singular primary types this check is very fast ans just
    calls isinstance.
    For SpecialForm annotations like Union and Parametrized types like T[T]
    or T[T, T] then this is a bit more costly.
    NOTE: Find ways to improve the execution time on this, like
    caching same value -> same type
    """

    origin = get_origin(other)
    args = get_args(other)

    if not args and isinstance(other, tuple):
        # Got (T[T],) from recursive call
        return any(is_type_of(value, item) for item in other)

    if args:
        if origin in [Union, UnionType]:
            return any(is_type_of(value, arg) for arg in args)
        elif origin in (list, tuple):
            return isinstance(value, (list, tuple)) and all(
                is_type_of(item, args) for item in value
            )
        elif origin is dict:
            k_type, v_type = args
            return isinstance(value, dict) and all(
                is_type_of(k, k_type) and is_type_of(v, v_type)
                for k, v in value.items()
            )

    if getattr(other, "_dynaconf_dictvalue", None):
        other = dict

    return isinstance(value, other)


def is_in(value, other) -> bool:
    """Existence"""
    pass


def is_not_in(value, other) -> bool:
    """Inexistence"""
    pass


def contains(value, other) -> bool:
    """Contains"""
    pass


def cont(value, other) -> bool:
    """backwards compatibility"""
    pass


def not_contains(value, other) -> bool:
    """Not Contains"""
    pass


def len_eq(value, other) -> bool:
    """Length Equal"""
    pass


def len_ne(value, other) -> bool:
    """Length Not equal"""
    pass


def len_min(value, other) -> bool:
    """Minimum length"""
    pass


def len_max(value, other) -> bool:
    """Maximum length"""
    pass


def startswith(value, term) -> bool:
    """returns value.startswith(term) result"""
    return value.startswith(term)


def endswith(value, term) -> bool:
    """returns value.endswith(term) result"""
    return value.endswith(term)


def not_startswith(value, term) -> bool:
    """returns not value.startswith(term) result"""
    pass


def not_endswith(value, term) -> bool:
    """returns not value.endswith(term) result"""
    pass


def regex(value, pattern: str | re.Pattern) -> bool:
    """Matches a regexp against the value"""
    pass


def not_regex(value, pattern: str | re.Pattern) -> bool:
    """Not Matches a regexp against the value"""
    pass
