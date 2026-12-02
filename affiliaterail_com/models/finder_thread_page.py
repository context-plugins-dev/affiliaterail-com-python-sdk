from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_thread import FinderThread, FinderThreadDict


class FinderThreadPage(SdkBaseModel):
    data: list[FinderThread]
    has_more: bool
    next_cursor: str | None
    """Pass as ``cursor`` with the same filters for the next page. Null on the last page."""


class FinderThreadPageDict(TypedDict):
    data: list[FinderThreadDict]
    has_more: bool
    next_cursor: str | None
