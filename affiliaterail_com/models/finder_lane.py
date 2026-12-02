from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.stage import StageOrStr


class FinderLane(SdkBaseModel):
    id: str
    """Prefixed id (``fpln_…``)"""

    object_: Literal["finder_lane"] = Field(default="finder_lane", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    stage: StageOrStr
    label: str
    position: int
    """Order inside its stage, from 0"""

    colour: str | None


class FinderLaneDict(TypedDict):
    id: str
    object_: Literal["finder_lane"]
    brand_id: str
    stage: StageOrStr
    label: str
    position: int
    colour: str | None
