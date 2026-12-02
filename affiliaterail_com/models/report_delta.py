from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .count_delta import CountDelta, CountDeltaDict
from .money_delta import MoneyDelta, MoneyDeltaDict


class ReportDelta(SdkBaseModel):
    """Totals against the previous period, basis points and all integers. Null when ``compare=none``."""

    clicks: CountDelta | None
    leads: CountDelta | None
    customers: CountDelta | None
    sales: CountDelta | None
    refunded: CountDelta | None
    revenue: MoneyDelta
    commissions: MoneyDelta


class ReportDeltaDict(TypedDict):
    clicks: CountDeltaDict | None
    leads: CountDeltaDict | None
    customers: CountDeltaDict | None
    sales: CountDeltaDict | None
    refunded: CountDeltaDict | None
    revenue: MoneyDeltaDict
    commissions: MoneyDeltaDict
