from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.term import TermOrStr


class PayoutBatch(SdkBaseModel):
    id: str
    """Prefixed id (``batch_…``)"""

    object_: Literal["payout_batch"] = Field(default="payout_batch", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    term: TermOrStr
    period_start: RFC3339DateTime
    """ISO-8601, UTC"""

    period_end: RFC3339DateTime
    """ISO-8601, UTC"""

    currency: str
    """ISO-4217"""

    total_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    payout_count: int
    generated_by_user_id: str | None
    executed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class PayoutBatchDict(TypedDict):
    id: str
    object_: Literal["payout_batch"]
    program_id: str
    term: TermOrStr
    period_start: RFC3339DateTime
    period_end: RFC3339DateTime
    currency: str
    total_minor: int
    payout_count: int
    generated_by_user_id: str | None
    executed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
