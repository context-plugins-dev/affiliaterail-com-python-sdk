from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.payout_method import PayoutMethodOrStr
from .enums.payout_term import PayoutTermOrStr
from .enums.processor import ProcessorOrStr
from .enums.status_affiliaterail_com_programs_api import StatusAffiliaterailComProgramsApiOrStr
from .program_stats import ProgramStats, ProgramStatsDict


class Program(SdkBaseModel):
    id: str
    """Prefixed id (``prg_…``)"""

    object_: Literal["program"] = Field(default="program", alias="object")
    name: str
    product_name: str
    website_url: str
    currency: str
    """ISO-4217"""

    status: StatusAffiliaterailComProgramsApiOrStr
    subdomain: str
    custom_domain: str | None
    terms_url: str | None
    terms_version: str | None
    cookie_days: int
    url_params: list[str]
    commission_on_net_revenue: bool
    holding_period_days: int
    min_payout_minor: int
    """Integer minor units (cents, pence). Never a float, never a string."""

    payout_term: PayoutTermOrStr
    payout_methods: list[PayoutMethodOrStr]
    block_self_referrals: bool
    blocked_countries: list[str]
    require_tax_forms: bool
    auto_payouts_enabled: bool
    processor: ProcessorOrStr | None
    stats: Optional[ProgramStats] = UNSET
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class ProgramDict(TypedDict):
    id: str
    object_: Literal["program"]
    name: str
    product_name: str
    website_url: str
    currency: str
    status: StatusAffiliaterailComProgramsApiOrStr
    subdomain: str
    custom_domain: str | None
    terms_url: str | None
    terms_version: str | None
    cookie_days: int
    url_params: list[str]
    commission_on_net_revenue: bool
    holding_period_days: int
    min_payout_minor: int
    payout_term: PayoutTermOrStr
    payout_methods: list[PayoutMethodOrStr]
    block_self_referrals: bool
    blocked_countries: list[str]
    require_tax_forms: bool
    auto_payouts_enabled: bool
    processor: ProcessorOrStr | None
    stats: NotRequired[ProgramStatsDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
