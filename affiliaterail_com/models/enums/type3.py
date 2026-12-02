from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type3(str, Enum):
    """``topic``: who writes about a subject. ``competitor``: who promotes a competitor. ``lookalike``: YouTube channels
    like one you name."""

    TOPIC = "topic"
    COMPETITOR = "competitor"
    LOOKALIKE = "lookalike"

    __str__ = str.__str__


Type3OrStr: TypeAlias = Annotated[Type3 | str, open_enum_validator(Type3)]
