from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Balance(SdkBaseModel):
    id: str
    """``bal_<partner_id>_<currency>``"""

    object_: Literal["balance"] = Field(default="balance", alias="object")
    partner_id: str
    """Prefixed id (``part_…``)"""

    currency: str
    """ISO-4217"""

    pending_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    due_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    paid_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class BalanceDict(TypedDict):
    id: str
    object_: Literal["balance"]
    partner_id: str
    currency: str
    pending_minor: int
    due_minor: int
    paid_minor: int
    updated_at: RFC3339DateTime
