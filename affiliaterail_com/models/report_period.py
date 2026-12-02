from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .report_row import ReportRow, ReportRowDict


class ReportPeriod(SdkBaseModel):
    """The window of the same length immediately before ``from``, in the same response, so no chart needs a second round
    trip. Null when ``compare=none``."""

    from_: RFC3339DateTime = Field(alias="from")
    """ISO-8601, UTC"""

    to: RFC3339DateTime
    """ISO-8601, UTC"""

    rows: list[ReportRow]
    totals: ReportRow


class ReportPeriodDict(TypedDict):
    from_: RFC3339DateTime
    to: RFC3339DateTime
    rows: list[ReportRowDict]
    totals: ReportRowDict
