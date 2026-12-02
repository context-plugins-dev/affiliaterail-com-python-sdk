from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.activity_outcome import ActivityOutcomeOrStr
from .enums.billing_type import BillingTypeOrStr
from .enums.interval import IntervalOrStr
from .enums.processor import ProcessorOrStr
from .write_warning import WriteWarning, WriteWarningDict


class SaleWithOutcome(SdkBaseModel):
    id: str
    """Prefixed id (``sale_…``)"""

    object_: Literal["sale"] = Field(default="sale", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    customer_id: str
    """Prefixed id (``cus_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    external_charge_id: str
    external_payment_intent_id: str | None
    processor: ProcessorOrStr
    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    tax_minor: int | None
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""

    billing_type: BillingTypeOrStr
    interval: IntervalOrStr | None
    product_id: str | None
    product_name: str | None
    is_first_sale: bool
    occurred_at: RFC3339DateTime
    """ISO-8601, UTC"""

    refunded_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    activity_outcome: ActivityOutcomeOrStr
    """``commission_created`` when the sale produced a commission; ``sale_recorded`` when we accepted the sale and paid
    nobody (see ``warnings`` for why)"""

    warnings: list[WriteWarning]
    """Partial-success notes; empty when a commission was created"""


class SaleWithOutcomeDict(TypedDict):
    id: str
    object_: Literal["sale"]
    program_id: str
    customer_id: str
    partner_id: str
    external_charge_id: str
    external_payment_intent_id: str | None
    processor: ProcessorOrStr
    amount_minor: int
    tax_minor: int | None
    currency: str
    billing_type: BillingTypeOrStr
    interval: IntervalOrStr | None
    product_id: str | None
    product_name: str | None
    is_first_sale: bool
    occurred_at: RFC3339DateTime
    refunded_at: RFC3339DateTime | None
    metadata: dict[str, Any] | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    activity_outcome: ActivityOutcomeOrStr
    warnings: list[WriteWarningDict]
