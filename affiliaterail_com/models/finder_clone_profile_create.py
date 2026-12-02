from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderCloneProfileCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    seeds: Optional[list[str]] = UNSET
    """Links to creators you already rate, one per item: a website, a YouTube channel, an Instagram or TikTok profile, a
    newsletter or a podcast. A bare ``@name`` is refused, because it could be anyone on three platforms."""

    prospect_ids: Optional[list[str]] = UNSET
    """Or pick them from your own prospects. Ten creators at most, pasted and picked together."""


class FinderCloneProfileCreateDict(TypedDict):
    brand_id: NotRequired[str]
    seeds: NotRequired[list[str]]
    prospect_ids: NotRequired[list[str]]
