from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HideReason(str, Enum):
    SELLS_OWN_PRODUCT = "sells_own_product"
    WRONG_AUDIENCE = "wrong_audience"
    TOO_SMALL = "too_small"
    TOO_BIG = "too_big"
    NOT_MY_TOPIC = "not_my_topic"
    OTHER = "other"

    __str__ = str.__str__


HideReasonOrStr: TypeAlias = Annotated[HideReason | str, open_enum_validator(HideReason)]
