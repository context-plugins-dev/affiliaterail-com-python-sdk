from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.direction import DirectionOrStr


class FinderThreadMessage(SdkBaseModel):
    id: str
    object_: Literal["finder_message"] = Field(default="finder_message", alias="object")
    direction: DirectionOrStr
    kind: str | None
    """How an inbound message was read: ``positive``, ``question``, ``bounce``, ``out_of_office`` and so on. Null for
    what you sent."""

    subject: str | None
    occurred_at: RFC3339DateTime
    """ISO-8601, UTC"""

    expired: bool
    """True once the 30-day expiry has removed the content. The row stays so the timeline is honest."""


class FinderThreadMessageDict(TypedDict):
    id: str
    object_: Literal["finder_message"]
    direction: DirectionOrStr
    kind: str | None
    subject: str | None
    occurred_at: RFC3339DateTime
    expired: bool
