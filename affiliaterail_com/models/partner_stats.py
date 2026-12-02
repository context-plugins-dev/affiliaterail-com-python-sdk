from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PartnerStats(SdkBaseModel):
    clicks: int
    referrals: int
    customers: int
    commissions_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    paid_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""


class PartnerStatsDict(TypedDict):
    clicks: int
    referrals: int
    customers: int
    commissions_minor: int
    paid_minor: int
    currency: str
