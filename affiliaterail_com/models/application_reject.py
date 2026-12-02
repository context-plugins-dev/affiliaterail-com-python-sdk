from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationReject(SdkBaseModel):
    reason: Optional[str] = UNSET
    """Shown to the applicant word for word. Blank falls back to the program's default sentence."""


class ApplicationRejectDict(TypedDict):
    reason: NotRequired[str]
