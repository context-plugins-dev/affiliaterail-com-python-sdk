from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class V1SalesRefundRequest(SdkBaseModel):
    refunded_at: Optional[RFC3339DateTime] = UNSET
    reason: Optional[str] = UNSET


class V1SalesRefundRequestDict(TypedDict):
    refunded_at: NotRequired[RFC3339DateTime]
    reason: NotRequired[str]
