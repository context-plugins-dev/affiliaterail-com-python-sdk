from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PayoutBatchCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    period_end: RFC3339DateTime
    """Last instant of the earning period"""

    period_start: Optional[RFC3339DateTime] = UNSET
    """ISO-8601, UTC"""

    partner_ids: Optional[list[str]] = UNSET
    group_id: Optional[str] = UNSET
    """Prefixed id (``grp_…``)"""

    ignore_threshold: bool = False


class PayoutBatchCreateDict(TypedDict):
    program_id: str
    period_end: RFC3339DateTime
    period_start: NotRequired[RFC3339DateTime]
    partner_ids: NotRequired[list[str]]
    group_id: NotRequired[str]
    ignore_threshold: NotRequired[bool]
