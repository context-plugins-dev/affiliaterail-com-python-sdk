from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class GroupUpdate(SdkBaseModel):
    name: Optional[str] = UNSET
    description: OptionalNullable[str] = UNSET
    landing_url: OptionalNullable[str] = UNSET
    is_private: Optional[bool] = UNSET
    is_default: Optional[bool] = UNSET


class GroupUpdateDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str | None]
    landing_url: NotRequired[str | None]
    is_private: NotRequired[bool]
    is_default: NotRequired[bool]
