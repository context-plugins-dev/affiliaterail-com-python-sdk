from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type1_affiliaterail_com_tax_forms_api import Type1AffiliaterailComTaxFormsApiOrStr


class Error1AffiliaterailComTaxFormsApi(SdkBaseModel):
    type_: Type1AffiliaterailComTaxFormsApiOrStr = Field(alias="type")
    code: str
    message: str
    param: Optional[str] = UNSET


class Error1AffiliaterailComTaxFormsApiDict(TypedDict):
    type_: Type1AffiliaterailComTaxFormsApiOrStr
    code: str
    message: str
    param: NotRequired[str]
