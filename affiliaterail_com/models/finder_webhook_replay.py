from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderWebhookReplay(SdkBaseModel):
    object_: Literal["finder_webhook_replay"] = Field(default="finder_webhook_replay", alias="object")
    delivery_id: str
    """The new delivery"""

    replay_of: str
    """Prefixed id (``fwd_…``)"""


class FinderWebhookReplayDict(TypedDict):
    object_: Literal["finder_webhook_replay"]
    delivery_id: str
    replay_of: str
