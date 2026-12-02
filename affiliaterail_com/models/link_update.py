from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class LinkUpdate(SdkBaseModel):
    destination_url: Optional[str] = UNSET
    label: OptionalNullable[str] = UNSET


class LinkUpdateDict(TypedDict):
    destination_url: NotRequired[str]
    label: NotRequired[str | None]
