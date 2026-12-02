from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SizeBand(str, Enum):
    """nano is under 10k followers, micro 10k to 100k, mid 100k to 1m, macro over 1m"""

    NANO = "nano"
    MICRO = "micro"
    MID = "mid"
    MACRO = "macro"
    MIXED = "mixed"
    UNKNOWN = "unknown"

    __str__ = str.__str__


SizeBandOrStr: TypeAlias = Annotated[SizeBand | str, open_enum_validator(SizeBand)]
