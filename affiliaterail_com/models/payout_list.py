from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payout import Payout, PayoutDict


class PayoutList(SdkBaseModel):
    data: list[Payout]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class PayoutListDict(TypedDict):
    data: list[PayoutDict]
    has_more: bool
    total_count: int
