from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_prospect import FinderProspect, FinderProspectDict
from .search_for_the_gap import SearchForTheGap, SearchForTheGapDict
from .understood import Understood, UnderstoodDict


class FinderAsk(SdkBaseModel):
    object_: Literal["finder_ask"] = Field(default="finder_ask", alias="object")
    understood: Understood
    """The filters the question set. Only what the question said or plainly meant"""

    not_understood: list[str]
    """Parts of the question no filter can hold, in your words"""

    matched: int
    """How many of this brand's prospects match"""

    prospects: list[FinderProspect]
    """The first matches, best fit first"""

    search_for_the_gap: SearchForTheGap | None
    """Set when under 10 match and the question had a topic: pass it to ``POST /searches`` to look for more. Asking
    never starts a search"""


class FinderAskDict(TypedDict):
    object_: Literal["finder_ask"]
    understood: UnderstoodDict
    not_understood: list[str]
    matched: int
    prospects: list[FinderProspectDict]
    search_for_the_gap: SearchForTheGapDict | None
