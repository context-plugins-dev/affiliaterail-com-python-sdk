from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .do_not_contact_finder_prospect_update import (
    DoNotContactFinderProspectUpdate,
    DoNotContactFinderProspectUpdateDict,
)


class FinderProspectUpdate(SdkBaseModel):
    assignee_user_id: OptionalNullable[str] = UNSET
    """A teammate's user id, or null for nobody"""

    tags: Optional[list[str]] = UNSET
    """Replaces the tags. At most 12, each up to 40 characters."""

    note: OptionalNullable[str] = UNSET
    """Adds a note to the prospect's thread, from whoever made the key. An empty note or null changes nothing. ``POST
    /prospects/{id}/notes`` does the same and lets you pick the author."""

    do_not_contact: Optional[DoNotContactFinderProspectUpdate] = UNSET
    """Marks this person do not contact across the organization. Lifting the mark is done in the app."""

    follow_up_on: OptionalNullable[str] = UNSET
    """A follow-up date, ``YYYY-MM-DD``, or null to clear it. Saved prospects only."""


class FinderProspectUpdateDict(TypedDict):
    assignee_user_id: NotRequired[str | None]
    tags: NotRequired[list[str]]
    note: NotRequired[str | None]
    do_not_contact: NotRequired[DoNotContactFinderProspectUpdateDict]
    follow_up_on: NotRequired[str | None]
