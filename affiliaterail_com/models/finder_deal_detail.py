from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_affiliaterail_com_recruit_affiliates_ai_api import StatusAffiliaterailComRecruitAffiliatesAiApiOrStr
from .enums.verdict import VerdictOrStr
from .finder_deal_terms import FinderDealTerms, FinderDealTermsDict
from .finder_deal_version import FinderDealVersion, FinderDealVersionDict


class FinderDealDetail(SdkBaseModel):
    id: str
    """Prefixed id (``fdl_…``)"""

    object_: Literal["finder_deal"] = Field(default="finder_deal", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    prospect_name: str
    status: StatusAffiliaterailComRecruitAffiliatesAiApiOrStr
    """``saved`` terms can change. ``agreed`` and ``activated`` are frozen."""

    version: int
    """Goes up by one each time new terms are offered"""

    terms: FinderDealTerms | None
    terms_summary: str | None
    verdict: VerdictOrStr | None
    their_ask: str | None
    notes: str | None
    agreed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    versions: list[FinderDealVersion]
    """Every version of the terms, oldest first"""


class FinderDealDetailDict(TypedDict):
    id: str
    object_: Literal["finder_deal"]
    brand_id: str
    prospect_id: str
    prospect_name: str
    status: StatusAffiliaterailComRecruitAffiliatesAiApiOrStr
    version: int
    terms: FinderDealTermsDict | None
    terms_summary: str | None
    verdict: VerdictOrStr | None
    their_ask: str | None
    notes: str | None
    agreed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    versions: list[FinderDealVersionDict]
