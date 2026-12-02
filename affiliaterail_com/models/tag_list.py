from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagList(SdkBaseModel):
    data: list[TagModel]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class TagListDict(TypedDict):
    data: list[TagModelDict]
    has_more: bool
    total_count: int
