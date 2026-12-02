from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FinderProspectSave(SdkBaseModel):
    ids: list[str]
    """1 to 100 prospect ids"""

    list_id: Optional[str] = UNSET
    """Also put them on this list"""


class FinderProspectSaveDict(TypedDict):
    ids: list[str]
    list_id: NotRequired[str]
