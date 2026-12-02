from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommissionCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    amount_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: Optional[str] = UNSET
    """ISO-4217"""

    customer_id: Optional[str] = UNSET
    """Prefixed id (``cus_…``)"""

    sale_id: Optional[str] = UNSET
    """Prefixed id (``sale_…``)"""

    reason: str
    """Why this commission exists; written to the audit log"""


class CommissionCreateDict(TypedDict):
    program_id: str
    partner_id: str
    amount_minor: int
    currency: NotRequired[str]
    customer_id: NotRequired[str]
    sale_id: NotRequired[str]
    reason: str
