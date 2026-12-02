from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_affiliaterail_com_recruit_affiliates_webhooks_api import (
    StatusAffiliaterailComRecruitAffiliatesWebhooksApiOrStr,
)
from .request import Request, RequestDict
from .response import Response, ResponseDict


class FinderWebhookDelivery(SdkBaseModel):
    id: str
    """Prefixed id (``fwd_…``)"""

    object_: Literal["finder_webhook_delivery"] = Field(default="finder_webhook_delivery", alias="object")
    endpoint_id: str
    """Prefixed id (``fwe_…``)"""

    event_id: str
    event_type: str
    status: StatusAffiliaterailComRecruitAffiliatesWebhooksApiOrStr
    attempts: int
    replay_of: str | None
    """The delivery this one replays, if it's a replay"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    request: Request
    """What was sent. The signature headers are worked out with the secrets live now."""

    response: Response
    """What came back. Nulls before the first try."""


class FinderWebhookDeliveryDict(TypedDict):
    id: str
    object_: Literal["finder_webhook_delivery"]
    endpoint_id: str
    event_id: str
    event_type: str
    status: StatusAffiliaterailComRecruitAffiliatesWebhooksApiOrStr
    attempts: int
    replay_of: str | None
    created_at: RFC3339DateTime
    request: RequestDict
    response: ResponseDict
