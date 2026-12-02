from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_activity import FinderActivity, FinderActivityDict


class FinderActivityPage(SdkBaseModel):
    data: list[FinderActivity]
    has_more: bool
    next_cursor: str | None
    """Pass as ``cursor`` with the same filters to get older lines. Null on the last page."""


class FinderActivityPageDict(TypedDict):
    data: list[FinderActivityDict]
    has_more: bool
    next_cursor: str | None
