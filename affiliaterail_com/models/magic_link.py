from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class MagicLink(SdkBaseModel):
    object_: Literal["magic_link"] = Field(default="magic_link", alias="object")
    partner_id: str
    """Prefixed id (``part_…``)"""

    url: str
    expires_at: RFC3339DateTime
    """ISO-8601, UTC"""


class MagicLinkDict(TypedDict):
    object_: Literal["magic_link"]
    partner_id: str
    url: str
    expires_at: RFC3339DateTime
