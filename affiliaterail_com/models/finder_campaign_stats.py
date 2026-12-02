from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderCampaignStats(SdkBaseModel):
    members: int
    enrolled: int
    sent: int
    replied: int
    bounced: int
    unsubscribed: int


class FinderCampaignStatsDict(TypedDict):
    members: int
    enrolled: int
    sent: int
    replied: int
    bounced: int
    unsubscribed: int
