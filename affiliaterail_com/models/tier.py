from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_deal_rate import FinderDealRate, FinderDealRateDict


class Tier(SdkBaseModel):
    after_customers: int
    rate: FinderDealRate


class TierDict(TypedDict):
    after_customers: int
    rate: FinderDealRateDict
