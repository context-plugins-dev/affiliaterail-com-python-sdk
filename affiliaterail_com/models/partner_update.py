from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status_affiliaterail_com_partners_api import StatusAffiliaterailComPartnersApiOrStr


class PartnerUpdate(SdkBaseModel):
    first_name: OptionalNullable[str] = UNSET
    last_name: OptionalNullable[str] = UNSET
    display_name: OptionalNullable[str] = UNSET
    company_name: OptionalNullable[str] = UNSET
    website_url: OptionalNullable[str] = UNSET
    country_code: OptionalNullable[str] = UNSET
    handle: Optional[str] = UNSET
    group_id: OptionalNullable[str] = UNSET
    """Prefixed id (``grp_…``)"""

    min_payout_minor: OptionalNullable[int] = UNSET
    """Integer minor units (cents, pence). Never a float, never a string."""

    status: Optional[StatusAffiliaterailComPartnersApiOrStr] = UNSET
    """Suspend or reinstate. Approval of a pending partner goes through applications."""

    suspension_reason: OptionalNullable[str] = UNSET
    tag_ids: Optional[list[str]] = UNSET
    """Replaces the partner's tags"""

    metadata: OptionalNullable[dict[str, Any]] = UNSET
    """Your own key/value data, stored as given"""


class PartnerUpdateDict(TypedDict):
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    display_name: NotRequired[str | None]
    company_name: NotRequired[str | None]
    website_url: NotRequired[str | None]
    country_code: NotRequired[str | None]
    handle: NotRequired[str]
    group_id: NotRequired[str | None]
    min_payout_minor: NotRequired[int | None]
    status: NotRequired[StatusAffiliaterailComPartnersApiOrStr]
    suspension_reason: NotRequired[str | None]
    tag_ids: NotRequired[list[str]]
    metadata: NotRequired[dict[str, Any] | None]
