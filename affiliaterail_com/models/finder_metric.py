from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderMetric(SdkBaseModel):
    name: str | None
    value: float | None
    band: str | None


class FinderMetricDict(TypedDict):
    name: str | None
    value: float | None
    band: str | None
