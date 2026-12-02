from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .deal import Deal, DealDict
from .enums.channel import ChannelOrStr
from .enums.stage import StageOrStr


class FinderPipelineCard(SdkBaseModel):
    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    name: str
    channel: ChannelOrStr
    url: str | None
    stage: StageOrStr
    assignee_user_id: str | None
    tags: list[str]
    deal: Deal | None
    campaign_id: str | None
    lane_id: str | None
    """The lane the card sits in inside its stage, from ``GET /lanes``, or null for the stage's main column"""

    follow_up_on: str | None
    """The follow-up date a teammate set, ``YYYY-MM-DD``, or null. The card shows as due from the start of that day
    (UTC)."""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderPipelineCardDict(TypedDict):
    prospect_id: str
    name: str
    channel: ChannelOrStr
    url: str | None
    stage: StageOrStr
    assignee_user_id: str | None
    tags: list[str]
    deal: DealDict | None
    campaign_id: str | None
    lane_id: str | None
    follow_up_on: str | None
    updated_at: RFC3339DateTime
