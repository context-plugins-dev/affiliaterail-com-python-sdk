from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Response(SdkBaseModel):
    """What came back. Nulls before the first try."""

    status: int | None
    body: str | None


class ResponseDict(TypedDict):
    status: int | None
    body: str | None
