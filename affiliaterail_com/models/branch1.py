from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.rate_type import RateTypeOrStr
from .unions.condition4 import Condition4, Condition4Dict


class Branch1(SdkBaseModel):
    id: Optional[str] = UNSET
    """Prefixed id (``flb_…``)"""

    label: OptionalNullable[str] = UNSET
    conditions: Condition4
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""

    rate_type: RateTypeOrStr
    rate_value: int


class Branch1Dict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str | None]
    conditions: Condition4Dict
    rate_type: RateTypeOrStr
    rate_value: int
