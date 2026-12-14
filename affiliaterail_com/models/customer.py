from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.processor import ProcessorOrStr
from .enums.status_refunded import StatusRefundedOrStr
from .enums.tracked_by import TrackedByOrStr


class Customer(SdkBaseModel):
    id: str
    """Prefixed id (``cus_…``)"""

    object_: Literal["customer"] = Field(default="customer", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    referral_id: str | None
    """Prefixed id (``ref_…``)"""

    link_id: str | None
    """Prefixed id (``lnk_…``)"""

    coupon_id: str | None
    """Prefixed id (``cpn_…``)"""

    processor: ProcessorOrStr | None
    external_customer_id: str | None
    external_subscription_id: str | None
    email: str | None
    name: str | None
    identifier: str | None
    status: StatusRefundedOrStr
    tracked_by: TrackedByOrStr
    lead_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    converted_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class CustomerDict(TypedDict):
    id: str
    object_: Literal["customer"]
    program_id: str
    partner_id: str
    referral_id: str | None
    link_id: str | None
    coupon_id: str | None
    processor: ProcessorOrStr | None
    external_customer_id: str | None
    external_subscription_id: str | None
    email: str | None
    name: str | None
    identifier: str | None
    status: StatusRefundedOrStr
    tracked_by: TrackedByOrStr
    lead_at: RFC3339DateTime | None
    converted_at: RFC3339DateTime | None
    metadata: dict[str, Any] | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
