from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stats_affiliaterail_com_groups_api import StatsAffiliaterailComGroupsApi, StatsAffiliaterailComGroupsApiDict


class Group(SdkBaseModel):
    id: str
    """Prefixed id (``grp_…``)"""

    object_: Literal["group"] = Field(default="group", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    slug: str
    description: str | None
    landing_url: str | None
    is_private: bool
    is_default: bool
    stats: Optional[StatsAffiliaterailComGroupsApi] = UNSET
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class GroupDict(TypedDict):
    id: str
    object_: Literal["group"]
    program_id: str
    name: str
    slug: str
    description: str | None
    landing_url: str | None
    is_private: bool
    is_default: bool
    stats: NotRequired[StatsAffiliaterailComGroupsApiDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
