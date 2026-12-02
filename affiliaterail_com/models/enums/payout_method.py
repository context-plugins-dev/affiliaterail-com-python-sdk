from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PayoutMethod(str, Enum):
    PAYPAL = "paypal"
    WISE = "wise"
    BANK_TRANSFER = "bank_transfer"
    WIRE = "wire"
    CRYPTO = "crypto"
    PAYONEER = "payoneer"

    __str__ = str.__str__


PayoutMethodOrStr: TypeAlias = Annotated[PayoutMethod | str, open_enum_validator(PayoutMethod)]
