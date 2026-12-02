from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Previous(str, Enum):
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


PreviousOrStr: TypeAlias = Annotated[Previous | str, open_enum_validator(Previous)]
