from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderNoteCreate(SdkBaseModel):
    body: str
    """Plain text, up to 5,000 characters."""

    author_user_id: Optional[str] = UNSET
    """A teammate's ``user_id`` from ``GET /team``. Leave it out and the note is from whoever made the key, or the
    account owner if they've left."""


class FinderNoteCreateDict(TypedDict):
    body: str
    author_user_id: NotRequired[str]
