from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Seats(SdkBaseModel):
    used: int
    members: int
    pending: int
    cap: int | None


class SeatsDict(TypedDict):
    used: int
    members: int
    pending: int
    cap: int | None
