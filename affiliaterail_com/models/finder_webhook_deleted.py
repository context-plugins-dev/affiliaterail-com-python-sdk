from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderWebhookDeleted(SdkBaseModel):
    id: str
    """Prefixed id (``fwe_…``)"""

    object_: Literal["finder_webhook_endpoint"] = Field(default="finder_webhook_endpoint", alias="object")
    deleted: Literal["True"] = "True"


class FinderWebhookDeletedDict(TypedDict):
    id: str
    object_: Literal["finder_webhook_endpoint"]
    deleted: Literal["True"]
