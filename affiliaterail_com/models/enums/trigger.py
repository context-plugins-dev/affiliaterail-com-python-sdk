from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Trigger(str, Enum):
    NEW_PAYMENT = "new_payment"
    NEW_SIGNUP = "new_signup"

    __str__ = str.__str__


TriggerOrStr: TypeAlias = Annotated[Trigger | str, open_enum_validator(Trigger)]
