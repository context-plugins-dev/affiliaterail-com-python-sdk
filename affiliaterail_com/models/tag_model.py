from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TagModel(SdkBaseModel):
    id: str
    """Prefixed id (``tag_…``)"""

    object_: Literal["tag"] = Field(default="tag", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    color: str
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class TagModelDict(TypedDict):
    id: str
    object_: Literal["tag"]
    program_id: str
    name: str
    color: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
