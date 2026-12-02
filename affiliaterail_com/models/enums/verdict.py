from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Verdict(str, Enum):
    RECOMMENDED = "recommended"
    YES_BUT_EXPENSIVE = "yes_but_expensive"
    OVERPRICED = "overpriced"
    MAYBE_LATER = "maybe_later"
    NOT_RECOMMENDED = "not_recommended"

    __str__ = str.__str__


VerdictOrStr: TypeAlias = Annotated[Verdict | str, open_enum_validator(Verdict)]
