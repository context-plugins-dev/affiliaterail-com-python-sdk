from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StageFinderStageChange(str, Enum):
    """``activated`` can't be set by hand: agree the terms and add them to AffiliateRail in the app."""

    SAVED = "saved"
    CONTACTING = "contacting"
    REPLIED = "replied"
    NEGOTIATING = "negotiating"
    ONBOARDING = "onboarding"
    ACTIVATED = "activated"
    NO_REPLY = "no_reply"
    DECLINED = "declined"
    ON_HOLD = "on_hold"

    __str__ = str.__str__


StageFinderStageChangeOrStr: TypeAlias = Annotated[
    StageFinderStageChange | str, open_enum_validator(StageFinderStageChange)
]
