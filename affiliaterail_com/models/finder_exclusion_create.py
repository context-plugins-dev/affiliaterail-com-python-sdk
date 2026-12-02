from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry import Entry, EntryDict


class FinderExclusionCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    entries: list[Entry]
    """Affiliates you already work with, so Discover never offers them. A YouTube ``@handle`` is counted as
    ``unresolved``: send the channel id."""


class FinderExclusionCreateDict(TypedDict):
    brand_id: NotRequired[str]
    entries: list[EntryDict]
