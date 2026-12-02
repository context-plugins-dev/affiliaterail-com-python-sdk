from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagUpdate(SdkBaseModel):
    name: Optional[str] = UNSET
    color: Optional[str] = UNSET


class TagUpdateDict(TypedDict):
    name: NotRequired[str]
    color: NotRequired[str]
