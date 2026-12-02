from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderSaveResult(SdkBaseModel):
    object_: Literal["finder_save_result"] = Field(default="finder_save_result", alias="object")
    saved: list[str]
    """The ids that weren't saved before this call"""

    needs_offer: bool
    """True when the brand has no default offer yet, so these have no deal until one is written"""


class FinderSaveResultDict(TypedDict):
    object_: Literal["finder_save_result"]
    saved: list[str]
    needs_offer: bool
