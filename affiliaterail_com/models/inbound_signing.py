from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InboundSigning(SdkBaseModel):
    object_: Literal["inbound_signing"] = Field(default="inbound_signing", alias="object")
    key_id: str
    required: bool


class InboundSigningDict(TypedDict):
    object_: Literal["inbound_signing"]
    key_id: str
    required: bool
