from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindDuration(str, Enum):
    LIFETIME = "lifetime"
    MONTHS = "months"
    FIRST_PAYMENT = "first_payment"

    __str__ = str.__str__


KindDurationOrStr: TypeAlias = Annotated[KindDuration | str, open_enum_validator(KindDuration)]
