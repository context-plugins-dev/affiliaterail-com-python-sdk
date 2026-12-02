from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderRequestLogEntry(SdkBaseModel):
    request_id: str
    method: str
    path: str
    status: int
    error_code: str | None
    duration_ms: int
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderRequestLogEntryDict(TypedDict):
    request_id: str
    method: str
    path: str
    status: int
    error_code: str | None
    duration_ms: int
    created_at: RFC3339DateTime
