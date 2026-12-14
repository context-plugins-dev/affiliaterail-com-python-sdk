from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_error_model import TypeErrorModelOrStr


class ErrorWithTypeAffiliaterailComTaxFormsApi(SdkBaseModel):
    type_: TypeErrorModelOrStr = Field(alias="type")
    code: str
    message: str
    param: Optional[str] = UNSET


class ErrorWithTypeAffiliaterailComTaxFormsApiDict(TypedDict):
    type_: TypeErrorModelOrStr
    code: str
    message: str
    param: NotRequired[str]
