from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ResourceCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    title: str
    url: str
    """Where the link points. File uploads happen in the dashboard; the API manages links and existing files."""

    folder: OptionalNullable[str] = UNSET
    group_ids: Optional[list[str]] = UNSET
    tag_ids: Optional[list[str]] = UNSET
    published: bool = True


class ResourceCreateDict(TypedDict):
    program_id: str
    title: str
    url: str
    folder: NotRequired[str | None]
    group_ids: NotRequired[list[str]]
    tag_ids: NotRequired[list[str]]
    published: NotRequired[bool]
