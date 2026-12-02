from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class CouponUpdate(SdkBaseModel):
    external_id: OptionalNullable[str] = UNSET
    partner_id: OptionalNullable[str] = UNSET
    """Prefixed id (``part_…``)"""


class CouponUpdateDict(TypedDict):
    external_id: NotRequired[str | None]
    partner_id: NotRequired[str | None]
