from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPartnerCreate(str, Enum):
    """``pending`` puts the partner in the review queue instead of activating them"""

    ACTIVE = "active"
    PENDING = "pending"

    __str__ = str.__str__


StatusPartnerCreateOrStr: TypeAlias = Annotated[StatusPartnerCreate | str, open_enum_validator(StatusPartnerCreate)]
