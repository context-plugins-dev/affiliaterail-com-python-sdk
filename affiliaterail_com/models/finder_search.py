from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.state_finder_search import StateFinderSearchOrStr
from .enums.type_finder_search import TypeFinderSearchOrStr


class FinderSearch(SdkBaseModel):
    id: str
    """Prefixed id (``fsc_…``)"""

    object_: Literal["finder_search"] = Field(default="finder_search", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    type_: TypeFinderSearchOrStr = Field(alias="type")
    seed: str
    """What was searched: the topic, the competitor's domain or handle, the YouTube channel, or for ``clone`` the
    creators it started from"""

    country: str | None
    """Topic and clone searches only"""

    label: str
    """What the app calls it in Recent searches"""

    state: StateFinderSearchOrStr
    found: int
    error: str | None
    credit_refunded: bool
    """True when the search failed and its credit came back"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    finished_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    livemode: bool


class FinderSearchDict(TypedDict):
    id: str
    object_: Literal["finder_search"]
    brand_id: str
    type_: TypeFinderSearchOrStr
    seed: str
    country: str | None
    label: str
    state: StateFinderSearchOrStr
    found: int
    error: str | None
    credit_refunded: bool
    created_at: RFC3339DateTime
    finished_at: RFC3339DateTime | None
    livemode: bool
