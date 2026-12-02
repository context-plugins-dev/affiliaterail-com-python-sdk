from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.last_direction import LastDirectionOrStr
from .enums.stage import StageOrStr
from .finder_thread_message import FinderThreadMessage, FinderThreadMessageDict


class FinderThreadDetail(SdkBaseModel):
    id: str
    """Prefixed id (``fth_…``)"""

    object_: Literal["finder_thread"] = Field(default="finder_thread", alias="object")
    prospect_id: str | None
    """The matched prospect, or null when the reply matches nobody yet"""

    name: str | None
    inbox_id: str | None
    inbox_address: str
    subject: str | None
    """Null once the 30-day mail expiry has cleared it"""

    reply_kind: str | None
    """What their latest message was: ``positive``, ``question``, ``not_now``, ``negative``, ``wrong_person`` or
    ``angry``. Null if they haven't written."""

    last_direction: LastDirectionOrStr | None
    last_message_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    message_count: int
    needs_reply: bool
    snoozed_until: RFC3339DateTime | None
    """ISO-8601, UTC"""

    handled_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    stage: StageOrStr | None
    owner_user_id: str | None
    campaign_id: str | None
    messages: list[FinderThreadMessage]
    """Oldest first. The API never returns message bodies: read them in the Mailroom."""


class FinderThreadDetailDict(TypedDict):
    id: str
    object_: Literal["finder_thread"]
    prospect_id: str | None
    name: str | None
    inbox_id: str | None
    inbox_address: str
    subject: str | None
    reply_kind: str | None
    last_direction: LastDirectionOrStr | None
    last_message_at: RFC3339DateTime | None
    message_count: int
    needs_reply: bool
    snoozed_until: RFC3339DateTime | None
    handled_at: RFC3339DateTime | None
    stage: StageOrStr | None
    owner_user_id: str | None
    campaign_id: str | None
    messages: list[FinderThreadMessageDict]
