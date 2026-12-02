from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1WebhookEndpointsDeliveriesResponse(SdkBaseModel):
    data: list[Any]
    has_more: bool
    total_count: int


class V1WebhookEndpointsDeliveriesResponseDict(TypedDict):
    data: list[Any]
    has_more: bool
    total_count: int
