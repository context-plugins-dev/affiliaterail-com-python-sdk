from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProgramStats(SdkBaseModel):
    partners: int
    active_partners: int
    clicks: int
    referrals: int
    customers: int
    sales_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    commissions_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""


class ProgramStatsDict(TypedDict):
    partners: int
    active_partners: int
    clicks: int
    referrals: int
    customers: int
    sales_minor: int
    commissions_minor: int
