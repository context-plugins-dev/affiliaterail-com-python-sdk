from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind1_affiliaterail_com_recruit_affiliates_ai_api import Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr


class FinderCreditEntry(SdkBaseModel):
    id: str
    """Prefixed id (``fce_…``)"""

    object_: Literal["finder_credit_entry"] = Field(default="finder_credit_entry", alias="object")
    kind: Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr
    amount: int
    """Negative for a spend, positive for a refund or a bonus"""

    reason: str
    related_id: str | None
    """The prospect a reveal was for, or the search"""

    refund_of: str | None
    """On a refund, the entry it gives back"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderCreditEntryDict(TypedDict):
    id: str
    object_: Literal["finder_credit_entry"]
    kind: Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr
    amount: int
    reason: str
    related_id: str | None
    refund_of: str | None
    created_at: RFC3339DateTime
