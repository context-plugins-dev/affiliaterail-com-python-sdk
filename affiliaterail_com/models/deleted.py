from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Deleted(SdkBaseModel):
    id: str
    """Prefixed id (``part_…``)"""

    object_: str = Field(alias="object")
    deleted: Literal["True"] = "True"


class DeletedDict(TypedDict):
    id: str
    object_: str
    deleted: Literal["True"]
