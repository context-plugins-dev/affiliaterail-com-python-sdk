from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DoNotContact(SdkBaseModel):
    reason: str
    at: str | None


class DoNotContactDict(TypedDict):
    reason: str
    at: str | None
