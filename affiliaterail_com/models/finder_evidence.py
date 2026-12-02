from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderEvidence(SdkBaseModel):
    url: str | None
    title: str | None
    content_type: str | None
    published_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    competitors_named: list[str]
    promotes_at: str | None
    rank_or_views: float | None


class FinderEvidenceDict(TypedDict):
    url: str | None
    title: str | None
    content_type: str | None
    published_at: RFC3339DateTime | None
    competitors_named: list[str]
    promotes_at: str | None
    rank_or_views: float | None
