from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActivityOutcome(str, Enum):
    """``commission_created`` when the sale produced a commission; ``sale_recorded`` when we accepted the sale and paid
    nobody (see ``warnings`` for why)"""

    COMMISSION_CREATED = "commission_created"
    SALE_RECORDED = "sale_recorded"

    __str__ = str.__str__


ActivityOutcomeOrStr: TypeAlias = Annotated[ActivityOutcome | str, open_enum_validator(ActivityOutcome)]
