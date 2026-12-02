from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrackedBy(str, Enum):
    LINK = "link"
    COUPON = "coupon"
    MANUAL = "manual"
    API = "api"

    __str__ = str.__str__


TrackedByOrStr: TypeAlias = Annotated[TrackedBy | str, open_enum_validator(TrackedBy)]
