from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind_affiliaterail_com_resources_api import KindAffiliaterailComResourcesApiOrStr


class Resource(SdkBaseModel):
    id: str
    """Prefixed id (``res_…``)"""

    object_: Literal["resource"] = Field(default="resource", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    kind: KindAffiliaterailComResourcesApiOrStr
    title: str
    url: str
    folder: str | None
    mime_type: str | None
    size_bytes: int | None
    group_ids: list[str]
    """Empty means every group sees it"""

    tag_ids: list[str]
    position: int
    published: bool
    published_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class ResourceDict(TypedDict):
    id: str
    object_: Literal["resource"]
    program_id: str
    kind: KindAffiliaterailComResourcesApiOrStr
    title: str
    url: str
    folder: str | None
    mime_type: str | None
    size_bytes: int | None
    group_ids: list[str]
    tag_ids: list[str]
    position: int
    published: bool
    published_at: RFC3339DateTime | None
    metadata: dict[str, Any] | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
