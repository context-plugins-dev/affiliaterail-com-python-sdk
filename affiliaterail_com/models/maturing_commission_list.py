from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .commission import Commission, CommissionDict


class MaturingCommissionList(SdkBaseModel):
    data: list[Commission]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class MaturingCommissionListDict(TypedDict):
    data: list[CommissionDict]
    has_more: bool
    total_count: int
