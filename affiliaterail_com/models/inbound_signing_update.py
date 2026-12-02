from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InboundSigningUpdate(SdkBaseModel):
    required: bool


class InboundSigningUpdateDict(TypedDict):
    required: bool
