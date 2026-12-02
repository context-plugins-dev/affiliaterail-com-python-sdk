from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhookEndpointCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    url: str
    event_types: Optional[list[str]] = UNSET
    """Empty means every event"""


class WebhookEndpointCreateDict(TypedDict):
    program_id: str
    url: str
    event_types: NotRequired[list[str]]
