from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinkCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    partner_id: str
    """Prefixed id (``part_…``)"""

    destination_url: str
    value: Optional[str] = UNSET
    """The tracking value; defaults to the partner's handle"""

    param: Optional[str] = UNSET
    label: Optional[str] = UNSET


class LinkCreateDict(TypedDict):
    program_id: str
    partner_id: str
    destination_url: str
    value: NotRequired[str]
    param: NotRequired[str]
    label: NotRequired[str]
