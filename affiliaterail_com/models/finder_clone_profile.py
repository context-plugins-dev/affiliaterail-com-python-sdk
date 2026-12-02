from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_clone_profile_body import FinderCloneProfileBody, FinderCloneProfileBodyDict
from .finder_clone_seed import FinderCloneSeed, FinderCloneSeedDict
from .rejected import Rejected, RejectedDict


class FinderCloneProfile(SdkBaseModel):
    object_: Literal["finder_clone_profile"] = Field(default="finder_clone_profile", alias="object")
    seeds: list[FinderCloneSeed]
    """The creators read, at most ten"""

    rejected: list[Rejected]
    """Lines that aren't a creator we can read, and why"""

    warning: str | None
    """Advice on the number of creators: three to seven works best"""

    unread: list[str]
    """Labels of creators we couldn't read. The profile is written from the rest."""

    searchable: bool
    """False when the profile has no topic, brand or hashtag, so a search would find nothing. Edit it before you start
    one."""

    profile: FinderCloneProfileBody


class FinderCloneProfileDict(TypedDict):
    object_: Literal["finder_clone_profile"]
    seeds: list[FinderCloneSeedDict]
    rejected: list[RejectedDict]
    warning: str | None
    unread: list[str]
    searchable: bool
    profile: FinderCloneProfileBodyDict
