from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderPipelineMetric(SdkBaseModel):
    key: str
    label: str
    all_time: float | None
    last_30_days: float | None


class FinderPipelineMetricDict(TypedDict):
    key: str
    label: str
    all_time: float | None
    last_30_days: float | None
