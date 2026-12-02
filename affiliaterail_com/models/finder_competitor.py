from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderCompetitor(SdkBaseModel):
    name: str
    domain: str | None
    count: int | None
    """How many prospects name this competitor, measured by a scan. Null until one has run."""


class FinderCompetitorDict(TypedDict):
    name: str
    domain: str | None
    count: int | None
