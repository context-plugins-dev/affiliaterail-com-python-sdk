from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status2_affiliaterail_com_customers_api import Status2AffiliaterailComCustomersApiOrStr


class CustomerUpdate(SdkBaseModel):
    email: OptionalNullable[EmailStr] = UNSET
    name: OptionalNullable[str] = UNSET
    identifier: OptionalNullable[str] = UNSET
    status: Optional[Status2AffiliaterailComCustomersApiOrStr] = UNSET
    """``refunded`` is written by the refund itself"""

    partner_id: Optional[str] = UNSET
    """Reassign; recorded as manual attribution"""

    metadata: OptionalNullable[dict[str, Any]] = UNSET
    """Your own key/value data, stored as given"""


class CustomerUpdateDict(TypedDict):
    email: NotRequired[EmailStr | None]
    name: NotRequired[str | None]
    identifier: NotRequired[str | None]
    status: NotRequired[Status2AffiliaterailComCustomersApiOrStr]
    partner_id: NotRequired[str]
    metadata: NotRequired[dict[str, Any] | None]
