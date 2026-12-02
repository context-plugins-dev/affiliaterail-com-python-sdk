from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderLanePlacement(SdkBaseModel):
    lane_id: str | None
    """A lane of the card's current stage, or null for the stage's main column"""


class FinderLanePlacementDict(TypedDict):
    lane_id: str | None
