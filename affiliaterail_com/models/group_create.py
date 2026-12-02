from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    description: Optional[str] = UNSET
    landing_url: Optional[str] = UNSET
    is_private: Optional[bool] = UNSET


class GroupCreateDict(TypedDict):
    program_id: str
    name: str
    description: NotRequired[str]
    landing_url: NotRequired[str]
    is_private: NotRequired[bool]
