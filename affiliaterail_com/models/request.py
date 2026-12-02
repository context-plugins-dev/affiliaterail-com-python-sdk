from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Request(SdkBaseModel):
    """What was sent. The signature headers are worked out with the secrets live now."""

    url: str
    headers: dict[str, str]
    body: str


class RequestDict(TypedDict):
    url: str
    headers: dict[str, str]
    body: str
