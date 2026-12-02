from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Skipped(SdkBaseModel):
    partner_id: str
    """Prefixed id (``part_…``)"""

    currency: str
    """ISO-4217"""

    status: str


class SkippedDict(TypedDict):
    partner_id: str
    currency: str
    status: str
