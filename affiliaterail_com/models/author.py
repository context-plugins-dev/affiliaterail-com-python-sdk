from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Author(SdkBaseModel):
    member_id: str | None
    """The author's team member id (``GET /team``), or null when they've left the team"""

    name: str


class AuthorDict(TypedDict):
    member_id: str | None
    name: str
