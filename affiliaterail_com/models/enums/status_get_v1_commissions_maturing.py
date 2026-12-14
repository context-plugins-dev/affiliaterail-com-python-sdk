from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetV1CommissionsMaturing(str, Enum):
    """Default: both"""

    APPROVED = "approved"
    PENDING = "pending"

    __str__ = str.__str__


StatusGetV1CommissionsMaturingOrStr: TypeAlias = Annotated[
    StatusGetV1CommissionsMaturing | str, open_enum_validator(StatusGetV1CommissionsMaturing)
]
