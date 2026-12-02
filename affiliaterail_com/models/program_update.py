from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.payout_term import PayoutTermOrStr
from .enums.status_affiliaterail_com_programs_api import StatusAffiliaterailComProgramsApiOrStr


class ProgramUpdate(SdkBaseModel):
    name: Optional[str] = UNSET
    product_name: Optional[str] = UNSET
    website_url: Optional[str] = UNSET
    status: Optional[StatusAffiliaterailComProgramsApiOrStr] = UNSET
    terms_url: OptionalNullable[str] = UNSET
    cookie_days: Optional[int] = UNSET
    commission_on_net_revenue: Optional[bool] = UNSET
    holding_period_days: Optional[int] = UNSET
    min_payout_minor: Optional[int] = UNSET
    """Integer minor units (cents, pence). Never a float, never a string."""

    payout_term: Optional[PayoutTermOrStr] = UNSET
    block_self_referrals: Optional[bool] = UNSET
    blocked_countries: Optional[list[str]] = UNSET
    require_tax_forms: Optional[bool] = UNSET


class ProgramUpdateDict(TypedDict):
    name: NotRequired[str]
    product_name: NotRequired[str]
    website_url: NotRequired[str]
    status: NotRequired[StatusAffiliaterailComProgramsApiOrStr]
    terms_url: NotRequired[str | None]
    cookie_days: NotRequired[int]
    commission_on_net_revenue: NotRequired[bool]
    holding_period_days: NotRequired[int]
    min_payout_minor: NotRequired[int]
    payout_term: NotRequired[PayoutTermOrStr]
    block_self_referrals: NotRequired[bool]
    blocked_countries: NotRequired[list[str]]
    require_tax_forms: NotRequired[bool]
