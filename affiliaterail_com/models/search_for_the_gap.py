from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchForTheGap(SdkBaseModel):
    """Set when under 10 match and the question had a topic: pass it to ``POST /searches`` to look for more. Asking
    never starts a search"""

    type_: Literal["topic"] = Field(default="topic", alias="type")
    seed: str


class SearchForTheGapDict(TypedDict):
    type_: Literal["topic"]
    seed: str
