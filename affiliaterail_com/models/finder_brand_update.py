from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .competitor import Competitor, CompetitorDict
from .finder_targeting import FinderTargeting, FinderTargetingDict


class FinderBrandUpdate(SdkBaseModel):
    summary: Optional[str] = UNSET
    country: Optional[str] = UNSET
    language: Optional[str] = UNSET
    competitors: Optional[list[Competitor]] = UNSET
    """Replaces the list. At most 10."""

    keywords: Optional[list[str]] = UNSET
    """Replaces the list. At most 20."""

    hashtags: Optional[list[str]] = UNSET
    """Replaces the list. At most 20."""

    targeting: Optional[FinderTargeting] = UNSET


class FinderBrandUpdateDict(TypedDict):
    summary: NotRequired[str]
    country: NotRequired[str]
    language: NotRequired[str]
    competitors: NotRequired[list[CompetitorDict]]
    keywords: NotRequired[list[str]]
    hashtags: NotRequired[list[str]]
    targeting: NotRequired[FinderTargetingDict]
