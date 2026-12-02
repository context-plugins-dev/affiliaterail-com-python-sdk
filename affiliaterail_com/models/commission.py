from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind import KindOrStr
from .enums.status_affiliaterail_com_commissions_api import StatusAffiliaterailComCommissionsApiOrStr


class Commission(SdkBaseModel):
    id: str
    """Prefixed id (``com_…``)"""

    object_: Literal["commission"] = Field(default="commission", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    sale_id: str | None
    """Prefixed id (``sale_…``)"""

    customer_id: str | None
    """Prefixed id (``cus_…``)"""

    rule_id: str | None
    """Which commission rule produced it"""

    rule_branch_id: str | None
    """And which branch"""

    kind: KindOrStr
    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    revenue_minor: int | None
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""

    status: StatusAffiliaterailComCommissionsApiOrStr
    mature_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    approved_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    voided_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    void_reason: str | None
    payout_id: str | None
    """Prefixed id (``pyt_…``)"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class CommissionDict(TypedDict):
    id: str
    object_: Literal["commission"]
    program_id: str
    partner_id: str
    sale_id: str | None
    customer_id: str | None
    rule_id: str | None
    rule_branch_id: str | None
    kind: KindOrStr
    amount_minor: int
    revenue_minor: int | None
    currency: str
    status: StatusAffiliaterailComCommissionsApiOrStr
    mature_at: RFC3339DateTime | None
    approved_at: RFC3339DateTime | None
    voided_at: RFC3339DateTime | None
    void_reason: str | None
    payout_id: str | None
    metadata: dict[str, Any] | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
