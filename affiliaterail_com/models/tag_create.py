from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    color: Optional[str] = UNSET


class TagCreateDict(TypedDict):
    program_id: str
    name: str
    color: NotRequired[str]
