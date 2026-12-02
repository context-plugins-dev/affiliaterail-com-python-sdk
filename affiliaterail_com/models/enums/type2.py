from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type2(str, Enum):
    TOPIC = "topic"
    COMPETITOR = "competitor"
    LOOKALIKE = "lookalike"
    CLONE = "clone"

    __str__ = str.__str__


Type2OrStr: TypeAlias = Annotated[Type2 | str, open_enum_validator(Type2)]
