from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastDirection(str, Enum):
    INBOUND = "inbound"
    OUTBOUND = "outbound"

    __str__ = str.__str__


LastDirectionOrStr: TypeAlias = Annotated[LastDirection | str, open_enum_validator(LastDirection)]
