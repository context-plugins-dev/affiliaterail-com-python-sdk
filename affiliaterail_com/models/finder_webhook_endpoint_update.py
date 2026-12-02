from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderWebhookEndpointUpdate(SdkBaseModel):
    enabled: bool
    """false stops deliveries until you turn it back on"""


class FinderWebhookEndpointUpdateDict(TypedDict):
    enabled: bool
