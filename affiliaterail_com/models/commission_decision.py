from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommissionDecision(SdkBaseModel):
    reason: Optional[str] = UNSET


class CommissionDecisionDict(TypedDict):
    reason: NotRequired[str]
