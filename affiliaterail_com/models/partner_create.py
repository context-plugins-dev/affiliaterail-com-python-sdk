from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status2_affiliaterail_com_partners_api import (
    Status2AffiliaterailComPartnersApi,
    Status2AffiliaterailComPartnersApiOrStr,
)


class PartnerCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    email: EmailStr
    first_name: Optional[str] = UNSET
    last_name: Optional[str] = UNSET
    company_name: Optional[str] = UNSET
    website_url: Optional[str] = UNSET
    country_code: Optional[str] = UNSET
    handle: Optional[str] = UNSET
    """2 to 32 chars, letters, digits, hyphens. Derived from the email when omitted."""

    group_id: Optional[str] = UNSET
    """Prefixed id (``grp_…``)"""

    status: Status2AffiliaterailComPartnersApiOrStr = Status2AffiliaterailComPartnersApi.ACTIVE
    """``pending`` puts the partner in the review queue instead of activating them"""

    metadata: OptionalNullable[dict[str, Any]] = UNSET
    """Your own key/value data, stored as given"""


class PartnerCreateDict(TypedDict):
    program_id: str
    email: EmailStr
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    company_name: NotRequired[str]
    website_url: NotRequired[str]
    country_code: NotRequired[str]
    handle: NotRequired[str]
    group_id: NotRequired[str]
    status: NotRequired[Status2AffiliaterailComPartnersApiOrStr]
    metadata: NotRequired[dict[str, Any] | None]
