from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCustomerUpdate(str, Enum):
    """``refunded`` is written by the refund itself"""

    LEAD = "lead"
    TRIAL = "trial"
    ACTIVE = "active"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusCustomerUpdateOrStr: TypeAlias = Annotated[StatusCustomerUpdate | str, open_enum_validator(StatusCustomerUpdate)]
