from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.kind_duration import KindDurationOrStr


class Duration(SdkBaseModel):
    kind: KindDurationOrStr
    months: OptionalNullable[int] = UNSET
    """With ``months``, how many"""


class DurationDict(TypedDict):
    kind: KindDurationOrStr
    months: NotRequired[int | None]
