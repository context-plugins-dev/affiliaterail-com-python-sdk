from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.verdict import VerdictOrStr
from .finder_deal_terms import FinderDealTerms, FinderDealTermsDict


class FinderDealUpdate(SdkBaseModel):
    terms: Optional[FinderDealTerms] = UNSET
    verdict: OptionalNullable[VerdictOrStr] = UNSET
    their_ask: OptionalNullable[str] = UNSET
    notes: OptionalNullable[str] = UNSET


class FinderDealUpdateDict(TypedDict):
    terms: NotRequired[FinderDealTermsDict]
    verdict: NotRequired[VerdictOrStr | None]
    their_ask: NotRequired[str | None]
    notes: NotRequired[str | None]
