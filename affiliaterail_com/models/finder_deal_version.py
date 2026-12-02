from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .finder_deal_terms import FinderDealTerms, FinderDealTermsDict


class FinderDealVersion(SdkBaseModel):
    version: int
    terms: FinderDealTerms | None
    terms_summary: str | None
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderDealVersionDict(TypedDict):
    version: int
    terms: FinderDealTermsDict | None
    terms_summary: str | None
    created_at: RFC3339DateTime
