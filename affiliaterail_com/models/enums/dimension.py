from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Dimension(str, Enum):
    PARTNER = "partner"
    LINK = "link"
    PRODUCT = "product"
    GROUP = "group"
    TAG = "tag"
    PERIOD = "period"

    __str__ = str.__str__


DimensionOrStr: TypeAlias = Annotated[Dimension | str, open_enum_validator(Dimension)]
