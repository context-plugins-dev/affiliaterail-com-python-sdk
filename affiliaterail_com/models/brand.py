from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Brand(SdkBaseModel):
    name: str
    domain: str | None


class BrandDict(TypedDict):
    name: str
    domain: str | None
