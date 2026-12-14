from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partner import Partner, PartnerDict


class V1Partners409ErrorPostV1Partners(SdkBaseModel):
    error: Optional[Any] = UNSET
    existing: Partner


class V1Partners409ErrorPostV1PartnersDict(TypedDict):
    error: NotRequired[Any]
    existing: PartnerDict
