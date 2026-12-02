from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .balance import Balance, BalanceDict


class BalanceList(SdkBaseModel):
    data: list[Balance]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class BalanceListDict(TypedDict):
    data: list[BalanceDict]
    has_more: bool
    total_count: int
