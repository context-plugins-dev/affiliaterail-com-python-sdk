from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CouponCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    code: str
    partner_id: Optional[str] = UNSET
    """Prefixed id (``part_…``)"""

    group_id: Optional[str] = UNSET
    """Prefixed id (``grp_…``)"""

    external_id: Optional[str] = UNSET


class CouponCreateDict(TypedDict):
    program_id: str
    code: str
    partner_id: NotRequired[str]
    group_id: NotRequired[str]
    external_id: NotRequired[str]
