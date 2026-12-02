from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderExclusionResult(SdkBaseModel):
    object_: Literal["finder_exclusion_result"] = Field(default="finder_exclusion_result", alias="object")
    added: int
    unresolved: int


class FinderExclusionResultDict(TypedDict):
    object_: Literal["finder_exclusion_result"]
    added: int
    unresolved: int
