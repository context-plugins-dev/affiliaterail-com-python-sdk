from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1WebhookEndpointsPingRequest(SdkBaseModel):
    event_type: Optional[str] = UNSET
    """Any type from the event catalogue. Defaults to ``sale.created``."""


class V1WebhookEndpointsPingRequestDict(TypedDict):
    event_type: NotRequired[str]
