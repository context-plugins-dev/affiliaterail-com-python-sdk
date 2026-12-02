from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CommissionReject(SdkBaseModel):
    reason: str


class CommissionRejectDict(TypedDict):
    reason: str
