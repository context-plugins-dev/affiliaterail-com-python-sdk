from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class FinderListMembers(SdkBaseModel):
    ids: list[str]
    """1 to 100 prospect ids"""

    on: bool = True
    """true adds them, false takes them off. Only saved prospects can be on a list."""


class FinderListMembersDict(TypedDict):
    ids: list[str]
    on: NotRequired[bool]
