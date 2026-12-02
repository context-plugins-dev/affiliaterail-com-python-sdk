from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .link import Link, LinkDict


class LinkList(SdkBaseModel):
    data: list[Link]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class LinkListDict(TypedDict):
    data: list[LinkDict]
    has_more: bool
    total_count: int
