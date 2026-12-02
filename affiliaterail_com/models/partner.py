from __future__ import annotations

from typing import Any, Literal

from pydantic import EmailStr, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status1_affiliaterail_com_partners_api import Status1AffiliaterailComPartnersApiOrStr
from .partner_stats import PartnerStats, PartnerStatsDict


class Partner(SdkBaseModel):
    id: str
    """Prefixed id (``part_…``)"""

    object_: Literal["partner"] = Field(default="partner", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    group_id: str | None
    """Prefixed id (``grp_…``)"""

    email: EmailStr
    first_name: str | None
    last_name: str | None
    display_name: str | None
    company_name: str | None
    website_url: str | None
    country_code: str | None
    language_code: str | None
    handle: str
    """The ``?ref=`` value"""

    status: Status1AffiliaterailComPartnersApiOrStr
    decline_reason: str | None
    suspension_reason: str | None
    currency: str
    """The program's currency; every amount on this partner is in it"""

    min_payout_minor: int | None
    """Per-partner threshold override; null means the program's"""

    terms_accepted_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    terms_version: str | None
    completed_onboarding: bool
    email_first_referral: bool
    email_new_referral: bool
    email_payout_paid: bool
    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    stats: Optional[PartnerStats] = UNSET
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class PartnerDict(TypedDict):
    id: str
    object_: Literal["partner"]
    program_id: str
    group_id: str | None
    email: EmailStr
    first_name: str | None
    last_name: str | None
    display_name: str | None
    company_name: str | None
    website_url: str | None
    country_code: str | None
    language_code: str | None
    handle: str
    status: Status1AffiliaterailComPartnersApiOrStr
    decline_reason: str | None
    suspension_reason: str | None
    currency: str
    min_payout_minor: int | None
    terms_accepted_at: RFC3339DateTime | None
    terms_version: str | None
    completed_onboarding: bool
    email_first_referral: bool
    email_new_referral: bool
    email_payout_paid: bool
    metadata: dict[str, Any] | None
    stats: NotRequired[PartnerStatsDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
