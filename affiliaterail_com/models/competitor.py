from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Competitor(SdkBaseModel):
    name: str
    domain: OptionalNullable[str] = UNSET


class CompetitorDict(TypedDict):
    name: str
    domain: NotRequired[str | None]
