from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_revision import RuleRevision, RuleRevisionDict


class RuleRevisionList(SdkBaseModel):
    data: list[RuleRevision]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class RuleRevisionListDict(TypedDict):
    data: list[RuleRevisionDict]
    has_more: bool
    total_count: int
