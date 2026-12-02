from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookEndpointUpdate(SdkBaseModel):
    url: Optional[str] = UNSET
    event_types: Optional[list[str]] = UNSET
    enabled: Optional[bool] = UNSET


class WebhookEndpointUpdateDict(TypedDict):
    url: NotRequired[str]
    event_types: NotRequired[list[str]]
    enabled: NotRequired[bool]
