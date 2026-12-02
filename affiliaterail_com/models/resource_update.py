from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ResourceUpdate(SdkBaseModel):
    title: Optional[str] = UNSET
    url: Optional[str] = UNSET
    """Links only; a file's URL is its blob"""

    folder: OptionalNullable[str] = UNSET
    group_ids: Optional[list[str]] = UNSET
    tag_ids: Optional[list[str]] = UNSET
    published: Optional[bool] = UNSET


class ResourceUpdateDict(TypedDict):
    title: NotRequired[str]
    url: NotRequired[str]
    folder: NotRequired[str | None]
    group_ids: NotRequired[list[str]]
    tag_ids: NotRequired[list[str]]
    published: NotRequired[bool]
