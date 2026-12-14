from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stage_finder_stage_change import StageFinderStageChangeOrStr


class FinderStageChange(SdkBaseModel):
    stage: StageFinderStageChangeOrStr
    """``activated`` can't be set by hand: agree the terms and add them to AffiliateRail in the app."""

    reason: Optional[str] = UNSET
    """Required for ``declined`` and ``on_hold``: a reason key from the app's list"""

    lane_id: Optional[str] = UNSET
    """Drop the card into this lane of the new stage. Leave out for the stage's main column."""


class FinderStageChangeDict(TypedDict):
    stage: StageFinderStageChangeOrStr
    reason: NotRequired[str]
    lane_id: NotRequired[str]
