from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderSegment(SdkBaseModel):
    id: str
    """Prefixed id (``fseg_…``)"""

    object_: Literal["finder_segment"] = Field(default="finder_segment", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    name: str
    colour: str | None
    """pink, sky, lilac, mint or coral"""

    filter: dict[str, Any] | None
    """The saved filter, as the app stores it. Null when it no longer reads, and then the segment matches nobody."""

    count: int
    """Saved prospects in it now"""

    with_email: int
    """How many of them have an email address"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderSegmentDict(TypedDict):
    id: str
    object_: Literal["finder_segment"]
    brand_id: str
    name: str
    colour: str | None
    filter: dict[str, Any] | None
    count: int
    with_email: int
    created_at: RFC3339DateTime
