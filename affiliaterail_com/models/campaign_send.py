from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CampaignSend(SdkBaseModel):
    program_id: str


class CampaignSendDict(TypedDict):
    program_id: str
