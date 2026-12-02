from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_exclusion import FinderExclusion, FinderExclusionDict


class FinderExclusionPage(SdkBaseModel):
    data: list[FinderExclusion]
    has_more: bool
    """True when ``next_cursor`` fetches more"""

    total_count: int
    """Every object matching the filters, ignoring the cursor"""

    next_cursor: str | None
    """Pass as ``cursor`` with the same filters to get the next page. Null on the last page."""


class FinderExclusionPageDict(TypedDict):
    data: list[FinderExclusionDict]
    has_more: bool
    total_count: int
    next_cursor: str | None
