from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind5(str, Enum):
    LIFETIME = "lifetime"
    MONTHS = "months"
    FIRST_PAYMENT = "first_payment"

    __str__ = str.__str__


Kind5OrStr: TypeAlias = Annotated[Kind5 | str, open_enum_validator(Kind5)]
