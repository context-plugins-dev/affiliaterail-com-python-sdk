from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_affiliaterail_com_messaging_api import StatusAffiliaterailComMessagingApiOrStr
from .stats_affiliaterail_com_messaging_api import (
    StatsAffiliaterailComMessagingApi,
    StatsAffiliaterailComMessagingApiDict,
)


class Campaign(SdkBaseModel):
    id: str
    """Prefixed id (``camp_…``)"""

    object_: Literal["campaign"] = Field(default="campaign", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    subject: str
    status: StatusAffiliaterailComMessagingApiOrStr
    scheduled_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    sent_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    stats: StatsAffiliaterailComMessagingApi
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class CampaignDict(TypedDict):
    id: str
    object_: Literal["campaign"]
    program_id: str
    name: str
    subject: str
    status: StatusAffiliaterailComMessagingApiOrStr
    scheduled_at: RFC3339DateTime | None
    sent_at: RFC3339DateTime | None
    stats: StatsAffiliaterailComMessagingApiDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
