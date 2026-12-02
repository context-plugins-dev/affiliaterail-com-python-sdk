from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .datum import Datum, DatumDict


class V1WebhookEventsResponse(SdkBaseModel):
    data: list[Datum]
    has_more: bool
    total_count: int


class V1WebhookEventsResponseDict(TypedDict):
    data: list[DatumDict]
    has_more: bool
    total_count: int
