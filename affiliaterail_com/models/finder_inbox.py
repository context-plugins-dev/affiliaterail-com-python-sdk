from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderInbox(SdkBaseModel):
    id: str
    """Prefixed id (``fin_…``)"""

    object_: Literal["finder_inbox"] = Field(default="finder_inbox", alias="object")
    address: str
    state: str
    kind: str | None
    connected_at: RFC3339DateTime
    """ISO-8601, UTC"""

    disconnected_at: str | None
    disconnect_reason: str | None


class FinderInboxDict(TypedDict):
    id: str
    object_: Literal["finder_inbox"]
    address: str
    state: str
    kind: str | None
    connected_at: RFC3339DateTime
    disconnected_at: str | None
    disconnect_reason: str | None
