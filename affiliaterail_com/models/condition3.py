from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .unions.condition4 import Condition4, Condition4Dict


class Condition3(SdkBaseModel):
    not_: Condition4 = Field(alias="not")
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""


class Condition3Dict(TypedDict):
    not_: Condition4Dict
