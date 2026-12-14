from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSequence(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"

    __str__ = str.__str__


StatusSequenceOrStr: TypeAlias = Annotated[StatusSequence | str, open_enum_validator(StatusSequence)]
