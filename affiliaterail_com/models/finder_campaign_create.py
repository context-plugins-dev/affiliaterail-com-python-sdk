from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderCampaignCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    name: str
    inbox_id: str
    """One of your connected inboxes, from ``GET /settings``"""

    list_id: Optional[str] = UNSET
    """Who to email: a list. Leave out for everyone saved and not yet contacted."""

    segment_id: Optional[str] = UNSET
    """Who to email: a segment, as it matches when the campaign is checked. Send ``list_id`` or ``segment_id``, not
    both."""


class FinderCampaignCreateDict(TypedDict):
    brand_id: NotRequired[str]
    name: str
    inbox_id: str
    list_id: NotRequired[str]
    segment_id: NotRequired[str]
