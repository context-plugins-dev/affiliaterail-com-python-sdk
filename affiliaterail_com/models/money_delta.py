from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MoneyDelta(SdkBaseModel):
    absolute_minor: int
    """current minus previous, integer minor units in the report's currency"""

    change_bps: int | None
    """The change as basis points of the previous value: +2083 = +20.83%. Null when the previous period was zero."""


class MoneyDeltaDict(TypedDict):
    absolute_minor: int
    change_bps: int | None
