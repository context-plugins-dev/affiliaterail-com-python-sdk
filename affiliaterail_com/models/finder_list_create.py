from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderListCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    name: str


class FinderListCreateDict(TypedDict):
    brand_id: NotRequired[str]
    name: str
