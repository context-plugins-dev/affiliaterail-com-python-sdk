from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderAskCreate(SdkBaseModel):
    brand_id: Optional[str] = UNSET
    """Which brand. Defaults to the organization's oldest."""

    question: str
    """What you want, in plain words. For example: UK bloggers who write about baby sleep and already work with my
    rivals"""

    limit: int = 10
    """How many matches to return, 1 to 25"""


class FinderAskCreateDict(TypedDict):
    brand_id: NotRequired[str]
    question: str
    limit: NotRequired[int]
