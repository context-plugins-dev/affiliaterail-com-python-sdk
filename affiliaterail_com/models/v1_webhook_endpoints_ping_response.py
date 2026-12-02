from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1WebhookEndpointsPingResponse(SdkBaseModel):
    object_: Literal["webhook_ping"] = Field(default="webhook_ping", alias="object")
    delivery_id: str
    outcome: str
    response_status: int | None


class V1WebhookEndpointsPingResponseDict(TypedDict):
    object_: Literal["webhook_ping"]
    delivery_id: str
    outcome: str
    response_status: int | None
