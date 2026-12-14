from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StageGetV1FinderLanes(str, Enum):
    """Only this stage's lanes"""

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


StageGetV1FinderLanesOrStr: TypeAlias = Annotated[
    StageGetV1FinderLanes | str, open_enum_validator(StageGetV1FinderLanes)
]
