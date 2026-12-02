from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Click(SdkBaseModel):
    id: str
    """Prefixed id (``clk_…``)"""

    object_: Literal["click"] = Field(default="click", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    link_id: str | None
    """Prefixed id (``lnk_…``)"""

    referral_id: str | None
    """Prefixed id (``ref_…``)"""

    user_agent: str | None
    referer: str | None
    country: str | None
    device: str | None
    landing_url: str | None
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class ClickDict(TypedDict):
    id: str
    object_: Literal["click"]
    program_id: str
    partner_id: str
    link_id: str | None
    referral_id: str | None
    user_agent: str | None
    referer: str | None
    country: str | None
    device: str | None
    landing_url: str | None
    created_at: RFC3339DateTime
