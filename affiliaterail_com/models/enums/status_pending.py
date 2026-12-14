from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPending(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    DECLINED = "declined"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusPendingOrStr: TypeAlias = Annotated[StatusPending | str, open_enum_validator(StatusPending)]
