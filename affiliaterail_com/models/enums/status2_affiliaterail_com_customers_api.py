from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status2AffiliaterailComCustomersApi(str, Enum):
    """``refunded`` is written by the refund itself"""

    LEAD = "lead"
    TRIAL = "trial"
    ACTIVE = "active"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"

    __str__ = str.__str__


Status2AffiliaterailComCustomersApiOrStr: TypeAlias = Annotated[
    Status2AffiliaterailComCustomersApi | str, open_enum_validator(Status2AffiliaterailComCustomersApi)
]
