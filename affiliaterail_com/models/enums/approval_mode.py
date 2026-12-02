from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalMode(str, Enum):
    IMMEDIATE = "immediate"
    AFTER_DAYS = "after_days"
    MANUAL = "manual"

    __str__ = str.__str__


ApprovalModeOrStr: TypeAlias = Annotated[ApprovalMode | str, open_enum_validator(ApprovalMode)]
