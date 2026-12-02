from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind1_affiliaterail_com_recruit_affiliates_ai_api import Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr


class FinderCreditBalance(SdkBaseModel):
    kind: Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr
    allowance: int | None
    """This period's allowance. Null means no limit."""

    spent: int
    """Spent this period, net of refunds"""

    remaining: int | None
    """Left, bonus credits included. Null means no limit."""

    resets_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderCreditBalanceDict(TypedDict):
    kind: Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr
    allowance: int | None
    spent: int
    remaining: int | None
    resets_at: RFC3339DateTime
