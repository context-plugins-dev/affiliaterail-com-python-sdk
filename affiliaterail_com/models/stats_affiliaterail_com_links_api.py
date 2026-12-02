from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatsAffiliaterailComLinksApi(SdkBaseModel):
    clicks: int
    referrals: int
    customers: int


class StatsAffiliaterailComLinksApiDict(TypedDict):
    clicks: int
    referrals: int
    customers: int
