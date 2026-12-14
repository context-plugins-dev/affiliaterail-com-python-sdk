from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFinderDealRate(str, Enum):
    PERCENT = "percent"
    FIXED = "fixed"

    __str__ = str.__str__


TypeFinderDealRateOrStr: TypeAlias = Annotated[TypeFinderDealRate | str, open_enum_validator(TypeFinderDealRate)]
