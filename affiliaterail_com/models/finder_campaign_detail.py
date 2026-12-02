from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .audience import Audience, AudienceDict
from .enums.state import StateOrStr
from .finder_campaign_stats import FinderCampaignStats, FinderCampaignStatsDict


class FinderCampaignDetail(SdkBaseModel):
    id: str
    """Prefixed id (``fca_…``)"""

    object_: Literal["finder_campaign"] = Field(default="finder_campaign", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    inbox_id: str | None
    name: str
    state: StateOrStr
    audience: Audience | None
    approved: bool
    """True once someone approved the current emails in the app"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    stats: FinderCampaignStats


class FinderCampaignDetailDict(TypedDict):
    id: str
    object_: Literal["finder_campaign"]
    brand_id: str
    inbox_id: str | None
    name: str
    state: StateOrStr
    audience: AudienceDict | None
    approved: bool
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    stats: FinderCampaignStatsDict
