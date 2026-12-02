from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Rejected(SdkBaseModel):
    line: str
    message: str


class RejectedDict(TypedDict):
    line: str
    message: str
