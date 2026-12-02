from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderScan(SdkBaseModel):
    id: str
    """Prefixed id (``fsc_…``)"""

    object_: Literal["finder_scan"] = Field(default="finder_scan", alias="object")
    trigger: str
    state: str
    found: int
    error: str | None
    started_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    finished_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderScanDict(TypedDict):
    id: str
    object_: Literal["finder_scan"]
    trigger: str
    state: str
    found: int
    error: str | None
    started_at: RFC3339DateTime | None
    finished_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
