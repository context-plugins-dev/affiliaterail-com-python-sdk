from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind_affiliaterail_com_recruit_affiliates_webhooks_api import (
    KindAffiliaterailComRecruitAffiliatesWebhooksApiOrStr,
)


class FinderWebhookEndpointWithSecret(SdkBaseModel):
    id: str
    """Prefixed id (``fwe_…``)"""

    object_: Literal["finder_webhook_endpoint"] = Field(default="finder_webhook_endpoint", alias="object")
    url: str
    kind: KindAffiliaterailComRecruitAffiliatesWebhooksApiOrStr
    """``slack`` sends a Slack message to a Slack incoming webhook address instead of signed JSON"""

    event_types: list[str]
    """The events this endpoint gets. Empty means every event."""

    enabled: bool
    livemode: bool
    """false for a test endpoint, which only gets test events"""

    previous_secret_expires_at: RFC3339DateTime | None
    """After a rotation, when the old secret stops signing. Null when only one secret is live."""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    secret: str
    """The signing secret. Shown here once, and never again. Keep it somewhere safe."""


class FinderWebhookEndpointWithSecretDict(TypedDict):
    id: str
    object_: Literal["finder_webhook_endpoint"]
    url: str
    kind: KindAffiliaterailComRecruitAffiliatesWebhooksApiOrStr
    event_types: list[str]
    enabled: bool
    livemode: bool
    previous_secret_expires_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    secret: str
