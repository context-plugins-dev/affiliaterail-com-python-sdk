from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .finder_scan import FinderScan, FinderScanDict


class Scans(SdkBaseModel):
    latest: FinderScan | None
    active: FinderScan | None
    next_scan_at: RFC3339DateTime | None
    """ISO-8601, UTC"""


class ScansDict(TypedDict):
    latest: FinderScanDict | None
    active: FinderScanDict | None
    next_scan_at: RFC3339DateTime | None
