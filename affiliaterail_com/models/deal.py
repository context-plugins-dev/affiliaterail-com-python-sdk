from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Deal(SdkBaseModel):
    id: str
    """Prefixed id (``fdl_…``)"""

    status: str


class DealDict(TypedDict):
    id: str
    status: str
