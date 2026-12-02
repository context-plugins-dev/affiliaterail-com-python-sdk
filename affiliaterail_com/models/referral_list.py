from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .referral import Referral, ReferralDict


class ReferralList(SdkBaseModel):
    data: list[Referral]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class ReferralListDict(TypedDict):
    data: list[ReferralDict]
    has_more: bool
    total_count: int
