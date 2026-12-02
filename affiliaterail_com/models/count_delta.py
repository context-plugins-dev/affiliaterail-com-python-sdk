from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CountDelta(SdkBaseModel):
    absolute: int
    """current minus previous"""

    change_bps: int | None
    """The change as basis points of the previous value: +2083 = +20.83%. Null when the previous period was zero."""


class CountDeltaDict(TypedDict):
    absolute: int
    change_bps: int | None
