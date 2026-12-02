from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PartnerAffiliaterailComRiskApi(SdkBaseModel):
    id: str
    """Prefixed id (``part_…``)"""

    name: str
    handle: str
    status: str


class PartnerAffiliaterailComRiskApiDict(TypedDict):
    id: str
    name: str
    handle: str
    status: str
