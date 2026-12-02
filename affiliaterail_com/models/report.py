from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .drill_down_config import DrillDownConfig, DrillDownConfigDict
from .enums.dimension import DimensionOrStr
from .report_delta import ReportDelta, ReportDeltaDict
from .report_period import ReportPeriod, ReportPeriodDict
from .report_row import ReportRow, ReportRowDict


class Report(SdkBaseModel):
    object_: Literal["report"] = Field(default="report", alias="object")
    dimension: DimensionOrStr
    currency: str
    """ISO-4217"""

    from_: RFC3339DateTime = Field(alias="from")
    """ISO-8601, UTC"""

    to: RFC3339DateTime
    """ISO-8601, UTC"""

    rows: list[ReportRow]
    totals: ReportRow
    previous_period: ReportPeriod | None
    """The window of the same length immediately before ``from``, in the same response, so no chart needs a second round
    trip. Null when ``compare=none``."""

    delta: ReportDelta | None
    """Totals against the previous period, basis points and all integers. Null when ``compare=none``."""

    drill_down_config: DrillDownConfig
    """How a row's ``key`` becomes a filter on the report and list endpoints"""


class ReportDict(TypedDict):
    object_: Literal["report"]
    dimension: DimensionOrStr
    currency: str
    from_: RFC3339DateTime
    to: RFC3339DateTime
    rows: list[ReportRowDict]
    totals: ReportRowDict
    previous_period: ReportPeriodDict | None
    delta: ReportDeltaDict | None
    drill_down_config: DrillDownConfigDict
