from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Datum(SdkBaseModel):
    type_: str = Field(alias="type")
    description: str
    example: Optional[Any] = UNSET


class DatumDict(TypedDict):
    type_: str
    description: str
    example: NotRequired[Any]
