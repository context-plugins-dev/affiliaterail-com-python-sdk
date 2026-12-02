from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderListMembersResult(SdkBaseModel):
    object_: Literal["finder_list_members_result"] = Field(default="finder_list_members_result", alias="object")
    list_id: str
    """Prefixed id (``fls_…``)"""

    changed: int


class FinderListMembersResultDict(TypedDict):
    object_: Literal["finder_list_members_result"]
    list_id: str
    changed: int
