from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderHideResult(SdkBaseModel):
    object_: Literal["finder_hide_result"] = Field(default="finder_hide_result", alias="object")
    hidden: list[str]
    effects: list[Any]
    """What the reason changed in the brand's settings, if anything"""


class FinderHideResultDict(TypedDict):
    object_: Literal["finder_hide_result"]
    hidden: list[str]
    effects: list[Any]
