from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOpen(str, Enum):
    OPEN = "open"
    REVIEWING = "reviewing"
    RESOLVED = "resolved"
    DISMISSED = "dismissed"

    __str__ = str.__str__


StatusOpenOrStr: TypeAlias = Annotated[StatusOpen | str, open_enum_validator(StatusOpen)]
