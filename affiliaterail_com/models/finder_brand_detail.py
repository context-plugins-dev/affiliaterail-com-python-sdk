from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .finder_competitor import FinderCompetitor, FinderCompetitorDict
from .finder_targeting import FinderTargeting, FinderTargetingDict
from .scans import Scans, ScansDict


class FinderBrandDetail(SdkBaseModel):
    id: str
    """Prefixed id (``fbr_…``)"""

    object_: Literal["finder_brand"] = Field(default="finder_brand", alias="object")
    domain: str
    name: str
    country: str
    language: str
    summary: str
    competitors: list[FinderCompetitor]
    keywords: list[str]
    hashtags: list[str]
    targeting: FinderTargeting
    onboarding_completed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    scans: Scans


class FinderBrandDetailDict(TypedDict):
    id: str
    object_: Literal["finder_brand"]
    domain: str
    name: str
    country: str
    language: str
    summary: str
    competitors: list[FinderCompetitorDict]
    keywords: list[str]
    hashtags: list[str]
    targeting: FinderTargetingDict
    onboarding_completed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    scans: ScansDict
