from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .finder_inbox import FinderInbox, FinderInboxDict
from .seats import Seats, SeatsDict


class FinderSettings(SdkBaseModel):
    object_: Literal["finder_settings"] = Field(default="finder_settings", alias="object")
    plan: str
    trial_ends_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    livemode: bool
    seats: Seats
    inboxes: list[FinderInbox]


class FinderSettingsDict(TypedDict):
    object_: Literal["finder_settings"]
    plan: str
    trial_ends_at: RFC3339DateTime | None
    livemode: bool
    seats: SeatsDict
    inboxes: list[FinderInboxDict]
