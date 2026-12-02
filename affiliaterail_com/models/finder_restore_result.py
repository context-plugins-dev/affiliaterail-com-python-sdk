from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderRestoreResult(SdkBaseModel):
    object_: Literal["finder_restore_result"] = Field(default="finder_restore_result", alias="object")
    restored: list[str]


class FinderRestoreResultDict(TypedDict):
    object_: Literal["finder_restore_result"]
    restored: list[str]
