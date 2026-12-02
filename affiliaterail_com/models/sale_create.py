from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.billing_type import BillingType, BillingTypeOrStr
from .enums.interval import IntervalOrStr


class SaleCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    customer_id: str
    """Prefixed id (``cus_…``)"""

    external_charge_id: str
    """Your charge id. One charge produces at most one sale, forever."""

    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    tax_minor: OptionalNullable[int] = UNSET
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""

    billing_type: BillingTypeOrStr = BillingType.SUBSCRIPTION
    interval: OptionalNullable[IntervalOrStr] = UNSET
    product_id: OptionalNullable[str] = UNSET
    product_name: OptionalNullable[str] = UNSET
    occurred_at: Optional[RFC3339DateTime] = UNSET
    """ISO-8601, UTC"""

    metadata: OptionalNullable[dict[str, Any]] = UNSET
    """Your own key/value data, stored as given"""


class SaleCreateDict(TypedDict):
    program_id: str
    customer_id: str
    external_charge_id: str
    amount_minor: int
    tax_minor: NotRequired[int | None]
    currency: str
    billing_type: NotRequired[BillingTypeOrStr]
    interval: NotRequired[IntervalOrStr | None]
    product_id: NotRequired[str | None]
    product_name: NotRequired[str | None]
    occurred_at: NotRequired[RFC3339DateTime]
    metadata: NotRequired[dict[str, Any] | None]
