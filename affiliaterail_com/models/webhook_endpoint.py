from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WebhookEndpoint(SdkBaseModel):
    id: str
    """Prefixed id (``whe_…``)"""

    object_: Literal["webhook_endpoint"] = Field(default="webhook_endpoint", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str | None
    """Prefixed id (``part_…``)"""

    url: str
    event_types: list[str]
    enabled: bool
    secret: Optional[str] = UNSET
    """Shown once, on creation"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class WebhookEndpointDict(TypedDict):
    id: str
    object_: Literal["webhook_endpoint"]
    program_id: str
    partner_id: str | None
    url: str
    event_types: list[str]
    enabled: bool
    secret: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
