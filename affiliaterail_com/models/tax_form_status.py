from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_affiliaterail_com_tax_forms_api import StatusAffiliaterailComTaxFormsApiOrStr
from .enums.type_affiliaterail_com_tax_forms_api import TypeAffiliaterailComTaxFormsApiOrStr


class TaxFormStatus(SdkBaseModel):
    id: str
    """Prefixed id (``tax_…``)"""

    object_: Literal["tax_form_status"] = Field(default="tax_form_status", alias="object")
    partner_id: str
    """Prefixed id (``part_…``)"""

    type_: TypeAffiliaterailComTaxFormsApiOrStr = Field(alias="type")
    status: StatusAffiliaterailComTaxFormsApiOrStr
    entity_type: str | None
    country_code: str | None
    signed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    expires_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class TaxFormStatusDict(TypedDict):
    id: str
    object_: Literal["tax_form_status"]
    partner_id: str
    type_: TypeAffiliaterailComTaxFormsApiOrStr
    status: StatusAffiliaterailComTaxFormsApiOrStr
    entity_type: str | None
    country_code: str | None
    signed_at: RFC3339DateTime | None
    expires_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
