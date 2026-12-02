from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .webhook_endpoint import WebhookEndpoint, WebhookEndpointDict


class WebhookEndpointList(SdkBaseModel):
    data: list[WebhookEndpoint]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class WebhookEndpointListDict(TypedDict):
    data: list[WebhookEndpointDict]
    has_more: bool
    total_count: int
