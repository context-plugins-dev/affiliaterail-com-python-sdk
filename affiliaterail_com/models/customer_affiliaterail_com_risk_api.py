from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerAffiliaterailComRiskApi(SdkBaseModel):
    id: str
    """Prefixed id (``cus_…``)"""

    label: str


class CustomerAffiliaterailComRiskApiDict(TypedDict):
    id: str
    label: str
