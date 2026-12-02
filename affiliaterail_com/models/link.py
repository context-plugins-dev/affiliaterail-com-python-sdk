from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .stats_affiliaterail_com_links_api import StatsAffiliaterailComLinksApi, StatsAffiliaterailComLinksApiDict


class Link(SdkBaseModel):
    id: str
    """Prefixed id (``lnk_…``)"""

    object_: Literal["link"] = Field(default="link", alias="object")
    partner_id: str
    """Prefixed id (``part_…``)"""

    param: str
    value: str
    destination_url: str
    url: str
    """The destination with the tracking parameter applied"""

    short_url: str | None
    short_slug: str | None
    short_domain: str | None
    label: str | None
    rate_override: Optional[Any] = UNSET
    stats: Optional[StatsAffiliaterailComLinksApi] = UNSET
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class LinkDict(TypedDict):
    id: str
    object_: Literal["link"]
    partner_id: str
    param: str
    value: str
    destination_url: str
    url: str
    short_url: str | None
    short_slug: str | None
    short_domain: str | None
    label: str | None
    rate_override: NotRequired[Any]
    stats: NotRequired[StatsAffiliaterailComLinksApiDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
