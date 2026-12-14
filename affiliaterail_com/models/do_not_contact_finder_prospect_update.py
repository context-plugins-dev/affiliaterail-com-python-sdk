from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason_do_not_contact import ReasonDoNotContactOrStr


class DoNotContactFinderProspectUpdate(SdkBaseModel):
    """Marks this person do not contact across the organization. Lifting the mark is done in the app."""

    reason: ReasonDoNotContactOrStr


class DoNotContactFinderProspectUpdateDict(TypedDict):
    reason: ReasonDoNotContactOrStr
