from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind_finder_webhook_endpoint_create import (
    KindFinderWebhookEndpointCreate,
    KindFinderWebhookEndpointCreateOrStr,
)


class FinderWebhookEndpointCreate(SdkBaseModel):
    url: str
    """A public https:// address"""

    kind: KindFinderWebhookEndpointCreateOrStr = KindFinderWebhookEndpointCreate.WEBHOOK
    event_types: Optional[list[str]] = UNSET
    """Event names from the catalogue on the webhooks docs page. Leave empty for every event."""

    livemode: bool = True
    """false makes a test endpoint"""


class FinderWebhookEndpointCreateDict(TypedDict):
    url: str
    kind: NotRequired[KindFinderWebhookEndpointCreateOrStr]
    event_types: NotRequired[list[str]]
    livemode: NotRequired[bool]
