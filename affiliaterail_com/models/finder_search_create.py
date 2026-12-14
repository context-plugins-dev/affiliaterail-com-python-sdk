from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_finder_search_create import TypeFinderSearchCreateOrStr


class FinderSearchCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    type_: TypeFinderSearchCreateOrStr = Field(alias="type")
    """``topic``: who writes about a subject. ``competitor``: who promotes a competitor. ``lookalike``: YouTube channels
    like one you name."""

    seed: str
    """The topic (3 to 80 characters), the competitor's domain or YouTube handle, or a YouTube channel, handle or video
    link"""

    country: Optional[str] = UNSET
    """ISO 3166-1 alpha-2. Required for ``topic``."""


class FinderSearchCreateDict(TypedDict):
    brand_id: NotRequired[str]
    type_: TypeFinderSearchCreateOrStr
    seed: str
    country: NotRequired[str]
