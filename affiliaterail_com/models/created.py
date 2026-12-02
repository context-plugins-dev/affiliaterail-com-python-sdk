from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_affiliaterail_com_payout_batches_api import StatusAffiliaterailComPayoutBatchesApiOrStr


class Created(SdkBaseModel):
    payout_id: str
    """Prefixed id (``pyt_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    currency: str
    """ISO-4217"""

    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    status: StatusAffiliaterailComPayoutBatchesApiOrStr
    reason: str | None


class CreatedDict(TypedDict):
    payout_id: str
    partner_id: str
    currency: str
    amount_minor: int
    status: StatusAffiliaterailComPayoutBatchesApiOrStr
    reason: str | None
