from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.method import MethodOrStr
from .enums.status_affiliaterail_com_payouts_api import StatusAffiliaterailComPayoutsApiOrStr


class Payout(SdkBaseModel):
    id: str
    """Prefixed id (``pyt_…``)"""

    object_: Literal["payout"] = Field(default="payout", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    batch_id: str | None
    """Prefixed id (``batch_…``)"""

    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""

    method: MethodOrStr | None
    status: StatusAffiliaterailComPayoutsApiOrStr
    not_eligible_reason: str | None
    """Why this partner was not paid this period, in words"""

    external_id: str | None
    error_code: str | None
    error_message: str | None
    period_start: RFC3339DateTime | None
    """ISO-8601, UTC"""

    period_end: RFC3339DateTime | None
    """ISO-8601, UTC"""

    paid_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class PayoutDict(TypedDict):
    id: str
    object_: Literal["payout"]
    program_id: str
    partner_id: str
    batch_id: str | None
    amount_minor: int
    currency: str
    method: MethodOrStr | None
    status: StatusAffiliaterailComPayoutsApiOrStr
    not_eligible_reason: str | None
    external_id: str | None
    error_code: str | None
    error_message: str | None
    period_start: RFC3339DateTime | None
    period_end: RFC3339DateTime | None
    paid_at: RFC3339DateTime | None
    metadata: dict[str, Any] | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
