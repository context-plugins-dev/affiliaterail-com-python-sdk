from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatsAffiliaterailComMessagingApi(SdkBaseModel):
    total: int
    queued: int
    sent: int
    failed: int
    opened: int
    skipped: int


class StatsAffiliaterailComMessagingApiDict(TypedDict):
    total: int
    queued: int
    sent: int
    failed: int
    opened: int
    skipped: int
