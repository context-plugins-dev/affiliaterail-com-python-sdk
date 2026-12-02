from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BillingType(str, Enum):
    ONE_TIME = "one_time"
    SUBSCRIPTION = "subscription"

    __str__ = str.__str__


BillingTypeOrStr: TypeAlias = Annotated[BillingType | str, open_enum_validator(BillingType)]
