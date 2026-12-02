from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class ErrorAffiliaterailComRecruitAffiliatesWebhooksApi(SdkBaseModel):
    type_: TypeOrStr = Field(alias="type")
    code: str
    message: str
    param: Optional[str] = UNSET
    docs_url: str
    """The paragraph in the Recruit Affiliates API docs that explains this code"""


class ErrorAffiliaterailComRecruitAffiliatesWebhooksApiDict(TypedDict):
    type_: TypeOrStr
    code: str
    message: str
    param: NotRequired[str]
    docs_url: str
