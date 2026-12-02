from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1PartnersSsoRequest(SdkBaseModel):
    ttl_seconds: Optional[int] = UNSET


class V1PartnersSsoRequestDict(TypedDict):
    ttl_seconds: NotRequired[int]
