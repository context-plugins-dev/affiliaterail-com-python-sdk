from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .duration import Duration, DurationDict
from .finder_deal_rate import FinderDealRate, FinderDealRateDict
from .tier import Tier, TierDict


class FinderDealTerms(SdkBaseModel):
    rate: FinderDealRate
    duration: Duration
    tiers: Optional[list[Tier]] = UNSET
    """Step-ups by customers referred. At most 5."""

    bonus_note: OptionalNullable[str] = UNSET
    gifting_note: OptionalNullable[str] = UNSET


class FinderDealTermsDict(TypedDict):
    rate: FinderDealRateDict
    duration: DurationDict
    tiers: NotRequired[list[TierDict]]
    bonus_note: NotRequired[str | None]
    gifting_note: NotRequired[str | None]
