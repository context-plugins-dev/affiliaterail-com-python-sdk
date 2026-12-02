from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.op import OpOrStr


class Condition(SdkBaseModel):
    field: str
    op: OpOrStr
    value: Optional[Any] = UNSET


class ConditionDict(TypedDict):
    field: str
    op: OpOrStr
    value: NotRequired[Any]
