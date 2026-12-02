from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind3(str, Enum):
    LIST = "list"
    STAGE = "stage"
    SEGMENT = "segment"

    __str__ = str.__str__


Kind3OrStr: TypeAlias = Annotated[Kind3 | str, open_enum_validator(Kind3)]
