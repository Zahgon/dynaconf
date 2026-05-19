import sys




if sys.version_info < (3, 10):
    from typing import Union

    UnionType = Union
    get_annotations = _get_annotations_for_python_39
else:
    from inspect import get_annotations
    from types import UnionType


__all__ = [
    "get_annotations",
    "UnionType",
]
