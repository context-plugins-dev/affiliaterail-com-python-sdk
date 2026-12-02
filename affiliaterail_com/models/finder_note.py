from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .author import Author, AuthorDict


class FinderNote(SdkBaseModel):
    id: str
    """Prefixed id (``fcn_…``)"""

    object_: Literal["finder_note"] = Field(default="finder_note", alias="object")
    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    body: str
    """Plain text. A mention of a teammate reads as @Name."""

    author: Author
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    edited: bool


class FinderNoteDict(TypedDict):
    id: str
    object_: Literal["finder_note"]
    prospect_id: str
    body: str
    author: AuthorDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    edited: bool
