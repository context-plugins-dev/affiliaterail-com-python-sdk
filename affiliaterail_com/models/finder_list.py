from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderList(SdkBaseModel):
    id: str
    """Prefixed id (``fls_…``)"""

    object_: Literal["finder_list"] = Field(default="finder_list", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    name: str
    colour: str | None
    count: int
    """Saved, visible prospects on the list"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderListDict(TypedDict):
    id: str
    object_: Literal["finder_list"]
    brand_id: str
    name: str
    colour: str | None
    count: int
    created_at: RFC3339DateTime
