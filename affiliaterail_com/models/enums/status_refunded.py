from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRefunded(str, Enum):
    LEAD = "lead"
    TRIAL = "trial"
    ACTIVE = "active"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusRefundedOrStr: TypeAlias = Annotated[StatusRefunded | str, open_enum_validator(StatusRefunded)]
