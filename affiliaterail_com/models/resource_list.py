from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource import Resource, ResourceDict


class ResourceList(SdkBaseModel):
    data: list[Resource]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class ResourceListDict(TypedDict):
    data: list[ResourceDict]
    has_more: bool
    total_count: int
