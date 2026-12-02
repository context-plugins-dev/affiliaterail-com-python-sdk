from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.stage import StageOrStr


class FinderLaneResult(SdkBaseModel):
    object_: Literal["finder_lane_change"] = Field(default="finder_lane_change", alias="object")
    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    stage: StageOrStr
    lane_id: str | None
    changed: bool


class FinderLaneResultDict(TypedDict):
    object_: Literal["finder_lane_change"]
    prospect_id: str
    stage: StageOrStr
    lane_id: str | None
    changed: bool
