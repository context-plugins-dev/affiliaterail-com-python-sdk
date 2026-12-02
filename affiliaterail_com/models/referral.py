from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_affiliaterail_com_referrals_api import StatusAffiliaterailComReferralsApiOrStr
from .enums.tracked_by import TrackedByOrStr


class Referral(SdkBaseModel):
    id: str
    """Prefixed id (``ref_…``)"""

    object_: Literal["referral"] = Field(default="referral", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    link_id: str | None
    """Prefixed id (``lnk_…``)"""

    landing_url: str | None
    utm: Optional[Any] = UNSET
    tracked_by: TrackedByOrStr
    status: StatusAffiliaterailComReferralsApiOrStr
    expires_at: RFC3339DateTime
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class ReferralDict(TypedDict):
    id: str
    object_: Literal["referral"]
    program_id: str
    partner_id: str
    link_id: str | None
    landing_url: str | None
    utm: NotRequired[Any]
    tracked_by: TrackedByOrStr
    status: StatusAffiliaterailComReferralsApiOrStr
    expires_at: RFC3339DateTime
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
