from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.kind5 import Kind5OrStr


class Duration(SdkBaseModel):
    kind: Kind5OrStr
    months: OptionalNullable[int] = UNSET
    """With ``months``, how many"""


class DurationDict(TypedDict):
    kind: Kind5OrStr
    months: NotRequired[int | None]
