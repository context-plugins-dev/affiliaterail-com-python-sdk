from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .coupon import Coupon, CouponDict


class CouponList(SdkBaseModel):
    data: list[Coupon]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class CouponListDict(TypedDict):
    data: list[CouponDict]
    has_more: bool
    total_count: int
