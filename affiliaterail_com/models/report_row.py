from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReportRow(SdkBaseModel):
    key: str | None
    """The grouping value: an id, a product name, an ISO day, or ``direct``. Null is "none"."""

    label: str
    clicks: int | None
    leads: int | None
    customers: int
    sales: int
    refunded: int
    revenue_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    commissions_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    conversion_bps: int | None
    """customers / clicks in basis points; null with no clicks"""

    refund_bps: int | None


class ReportRowDict(TypedDict):
    key: str | None
    label: str
    clicks: int | None
    leads: int | None
    customers: int
    sales: int
    refunded: int
    revenue_minor: int
    commissions_minor: int
    conversion_bps: int | None
    refund_bps: int | None
