from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DrillDownConfig(SdkBaseModel):
    """How a row's ``key`` becomes a filter on the report and list endpoints"""

    field: str
    filter_type: str
    value_prop: str


class DrillDownConfigDict(TypedDict):
    field: str
    filter_type: str
    value_prop: str
