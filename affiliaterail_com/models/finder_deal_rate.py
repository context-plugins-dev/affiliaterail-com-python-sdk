from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.type1 import Type1OrStr


class FinderDealRate(SdkBaseModel):
    type_: Type1OrStr = Field(alias="type")
    rate_bps: OptionalNullable[int] = UNSET
    """Percent rates: basis points, 2000 is 20%"""

    amount_minor: OptionalNullable[int] = UNSET
    """Fixed rates: integer minor units, 1500 is 15.00"""

    currency: OptionalNullable[str] = UNSET
    """Fixed rates: ISO 4217, like USD"""


class FinderDealRateDict(TypedDict):
    type_: Type1OrStr
    rate_bps: NotRequired[int | None]
    amount_minor: NotRequired[int | None]
    currency: NotRequired[str | None]
