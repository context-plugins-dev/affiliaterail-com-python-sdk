from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFinderSearchCreate(str, Enum):
    """``topic``: who writes about a subject. ``competitor``: who promotes a competitor. ``lookalike``: YouTube channels
    like one you name."""

    TOPIC = "topic"
    COMPETITOR = "competitor"
    LOOKALIKE = "lookalike"

    __str__ = str.__str__


TypeFinderSearchCreateOrStr: TypeAlias = Annotated[
    TypeFinderSearchCreate | str, open_enum_validator(TypeFinderSearchCreate)
]
