from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .risk_flag import RiskFlag, RiskFlagDict


class RiskFlagList(SdkBaseModel):
    data: list[RiskFlag]
    has_more: bool
    total_count: int


class RiskFlagListDict(TypedDict):
    data: list[RiskFlagDict]
    has_more: bool
    total_count: int
