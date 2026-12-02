from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PayoutMarkPaid(SdkBaseModel):
    paid_at: Optional[RFC3339DateTime] = UNSET
    """ISO-8601, UTC"""

    external_id: Optional[str] = UNSET
    """Your reference from the payout method you paid through"""


class PayoutMarkPaidDict(TypedDict):
    paid_at: NotRequired[RFC3339DateTime]
    external_id: NotRequired[str]
