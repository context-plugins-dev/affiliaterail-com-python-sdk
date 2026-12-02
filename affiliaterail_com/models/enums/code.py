from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    NO_PARTNER_ATTRIBUTED = "no_partner_attributed"
    NO_COMMISSION_FROM_RULES = "no_commission_from_rules"
    FIXED_RATE_CURRENCY_MISMATCH = "fixed_rate_currency_mismatch"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
