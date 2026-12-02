from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status_affiliaterail_com_customers_api import (
    StatusAffiliaterailComCustomersApi,
    StatusAffiliaterailComCustomersApiOrStr,
)


class CustomerCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: Optional[str] = UNSET
    """Attribute directly to a partner"""

    click_id: Optional[str] = UNSET
    """Or attribute through the click the visitor arrived on (one of partner_id or click_id is required)"""

    email: Optional[EmailStr] = UNSET
    name: Optional[str] = UNSET
    identifier: Optional[str] = UNSET
    """Your own id for this customer"""

    external_customer_id: Optional[str] = UNSET
    """The processor's customer id, used to match incoming charges"""

    status: StatusAffiliaterailComCustomersApiOrStr = StatusAffiliaterailComCustomersApi.LEAD
    metadata: OptionalNullable[dict[str, Any]] = UNSET
    """Your own key/value data, stored as given"""


class CustomerCreateDict(TypedDict):
    program_id: str
    partner_id: NotRequired[str]
    click_id: NotRequired[str]
    email: NotRequired[EmailStr]
    name: NotRequired[str]
    identifier: NotRequired[str]
    external_customer_id: NotRequired[str]
    status: NotRequired[StatusAffiliaterailComCustomersApiOrStr]
    metadata: NotRequired[dict[str, Any] | None]
