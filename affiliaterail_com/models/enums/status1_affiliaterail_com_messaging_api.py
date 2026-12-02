from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1AffiliaterailComMessagingApi(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"

    __str__ = str.__str__


Status1AffiliaterailComMessagingApiOrStr: TypeAlias = Annotated[
    Status1AffiliaterailComMessagingApi | str, open_enum_validator(Status1AffiliaterailComMessagingApi)
]
