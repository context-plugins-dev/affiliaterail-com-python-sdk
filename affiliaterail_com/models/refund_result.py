from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class RefundResult(SdkBaseModel):
    object_: Literal["refund"] = Field(default="refund", alias="object")
    sale_id: str
    """Prefixed id (``sale_…``)"""

    voided_commissions: int
    clawback_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    currency: str
    """ISO-4217"""

    refunded_at: RFC3339DateTime
    """ISO-8601, UTC"""


class RefundResultDict(TypedDict):
    object_: Literal["refund"]
    sale_id: str
    voided_commissions: int
    clawback_minor: int
    currency: str
    refunded_at: RFC3339DateTime
