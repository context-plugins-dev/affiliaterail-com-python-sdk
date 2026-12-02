from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .campaign import Campaign, CampaignDict


class CampaignList(SdkBaseModel):
    data: list[Campaign]
    has_more: bool
    total_count: int


class CampaignListDict(TypedDict):
    data: list[CampaignDict]
    has_more: bool
    total_count: int
