from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.stage import StageOrStr
from .finder_pipeline_card import FinderPipelineCard, FinderPipelineCardDict


class Column(SdkBaseModel):
    stage: StageOrStr
    count: int
    """Every card in the stage; ``cards`` holds up to 100"""

    cards: list[FinderPipelineCard]


class ColumnDict(TypedDict):
    stage: StageOrStr
    count: int
    cards: list[FinderPipelineCardDict]
