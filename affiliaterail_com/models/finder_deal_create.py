from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finder_deal_terms import FinderDealTerms, FinderDealTermsDict


class FinderDealCreate(SdkBaseModel):
    prospect_id: str
    """A saved prospect. The deal starts from the brand's default offer."""

    terms: Optional[FinderDealTerms] = UNSET


class FinderDealCreateDict(TypedDict):
    prospect_id: str
    terms: NotRequired[FinderDealTermsDict]
