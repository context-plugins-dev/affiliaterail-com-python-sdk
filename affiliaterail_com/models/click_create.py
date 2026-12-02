from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClickCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    value: str
    """The partner handle or link value the visitor arrived with"""

    param: str = "ref"
    landing_url: str
    visitor_token: str
    """Your stable identifier for this visitor; the same token across clicks makes one referral"""

    referrer: Optional[str] = UNSET
    ip: Optional[str] = UNSET
    """Hashed on write, never stored"""

    user_agent: Optional[str] = UNSET
    country: Optional[str] = UNSET
    device: Optional[str] = UNSET


class ClickCreateDict(TypedDict):
    program_id: str
    value: str
    param: NotRequired[str]
    landing_url: str
    visitor_token: str
    referrer: NotRequired[str]
    ip: NotRequired[str]
    user_agent: NotRequired[str]
    country: NotRequired[str]
    device: NotRequired[str]
