from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1WebhookDeliveriesReplayResponse(SdkBaseModel):
    object_: Literal["webhook_replay"] = Field(default="webhook_replay", alias="object")
    delivery_id: str
    """The new pending delivery"""

    replay_of: str


class V1WebhookDeliveriesReplayResponseDict(TypedDict):
    object_: Literal["webhook_replay"]
    delivery_id: str
    replay_of: str
