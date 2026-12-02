from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Error1(SdkBaseModel):
    type_: TypeOrStr = Field(alias="type")
    code: str
    message: str
    param: Optional[str] = UNSET


class Error1Dict(TypedDict):
    type_: TypeOrStr
    code: str
    message: str
    param: NotRequired[str]
