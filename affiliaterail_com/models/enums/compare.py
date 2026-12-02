from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Compare(str, Enum):
    """``previous_period`` (the default) returns the preceding window and the delta in the same response"""

    PREVIOUS_PERIOD = "previous_period"
    NONE = "none"

    __str__ = str.__str__


CompareOrStr: TypeAlias = Annotated[Compare | str, open_enum_validator(Compare)]
