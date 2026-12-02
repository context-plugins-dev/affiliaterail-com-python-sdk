from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Counts(SdkBaseModel):
    enrolled: int
    active: int
    completed: int


class CountsDict(TypedDict):
    enrolled: int
    active: int
    completed: int
