from __future__ import annotations

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .unions.condition4 import Condition4, Condition4Dict


class Condition2(SdkBaseModel):
    any: list[Condition4]


class Condition2Dict(TypedDict):
    any: list[Condition4Dict]
