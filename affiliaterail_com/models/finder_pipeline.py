from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .column import Column, ColumnDict
from .finder_pipeline_metric import FinderPipelineMetric, FinderPipelineMetricDict


class FinderPipeline(SdkBaseModel):
    object_: Literal["finder_pipeline"] = Field(default="finder_pipeline", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    columns: list[Column]
    metrics: list[FinderPipelineMetric]


class FinderPipelineDict(TypedDict):
    object_: Literal["finder_pipeline"]
    brand_id: str
    columns: list[ColumnDict]
    metrics: list[FinderPipelineMetricDict]
