from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role import RoleOrStr


class FinderTeamMember(SdkBaseModel):
    id: str
    """The team member id, as webhook events name it (``tm_...``)"""

    object_: Literal["finder_team_member"] = Field(default="finder_team_member", alias="object")
    user_id: str
    """What ``assignee_user_id`` and ``author_user_id`` take"""

    name: str
    role: RoleOrStr
    email: str | None
    """Shown only when the key was made by an owner or an admin"""


class FinderTeamMemberDict(TypedDict):
    id: str
    object_: Literal["finder_team_member"]
    user_id: str
    name: str
    role: RoleOrStr
    email: str | None
