from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stats import Stats, StatsDict


class Coupon(SdkBaseModel):
    id: str
    """Prefixed id (``cpn_…``)"""

    object_: Literal["coupon"] = Field(default="coupon", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str | None
    """Prefixed id (``part_…``)"""

    group_id: str | None
    """Prefixed id (``grp_…``)"""

    code: str
    external_id: str | None
    """The processor's own promotion id, and the only thing a sale is matched on"""

    stats: Optional[Stats] = UNSET
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class CouponDict(TypedDict):
    id: str
    object_: Literal["coupon"]
    program_id: str
    partner_id: str | None
    group_id: str | None
    code: str
    external_id: str | None
    stats: NotRequired[StatsDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
