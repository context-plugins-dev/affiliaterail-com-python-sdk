from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.previous import PreviousOrStr
from .enums.stage import StageOrStr


class FinderStageResult(SdkBaseModel):
    object_: Literal["finder_stage_change"] = Field(default="finder_stage_change", alias="object")
    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    previous: PreviousOrStr
    stage: StageOrStr
    changed: bool


class FinderStageResultDict(TypedDict):
    object_: Literal["finder_stage_change"]
    prospect_id: str
    previous: PreviousOrStr
    stage: StageOrStr
    changed: bool
