from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason1 import Reason1OrStr


class DoNotContact1(SdkBaseModel):
    """Marks this person do not contact across the organization. Lifting the mark is done in the app."""

    reason: Reason1OrStr


class DoNotContact1Dict(TypedDict):
    reason: Reason1OrStr
