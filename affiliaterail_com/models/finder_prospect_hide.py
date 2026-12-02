from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason import ReasonOrStr


class FinderProspectHide(SdkBaseModel):
    ids: list[str]
    """1 to 100 prospect ids"""

    reason: ReasonOrStr
    """Why they're not a fit. Some reasons also tune the brand's settings; ``effects`` in the answer says which."""


class FinderProspectHideDict(TypedDict):
    ids: list[str]
    reason: ReasonOrStr
