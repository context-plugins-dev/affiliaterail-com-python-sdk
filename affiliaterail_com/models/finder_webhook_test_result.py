from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderWebhookTestResult(SdkBaseModel):
    object_: Literal["finder_webhook_test"] = Field(default="finder_webhook_test", alias="object")
    delivery_id: str
    """Prefixed id (``fwd_…``)"""

    outcome: str
    """``delivered``, ``failed``, ``retry``, ``skipped`` or ``pending``. A test is never retried."""

    response_status: int | None


class FinderWebhookTestResultDict(TypedDict):
    object_: Literal["finder_webhook_test"]
    delivery_id: str
    outcome: str
    response_status: int | None
