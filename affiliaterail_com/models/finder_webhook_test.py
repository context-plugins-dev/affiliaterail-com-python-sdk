from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderWebhookTest(SdkBaseModel):
    event_type: Optional[str] = UNSET
    """Any event from the catalogue. Defaults to the endpoint's first event, or ``search.completed``."""


class FinderWebhookTestDict(TypedDict):
    event_type: NotRequired[str]
