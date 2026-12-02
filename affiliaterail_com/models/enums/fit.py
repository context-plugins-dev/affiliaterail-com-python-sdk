from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Fit(str, Enum):
    STRONG = "strong"
    GOOD = "good"
    POSSIBLE = "possible"
    WEAK = "weak"

    __str__ = str.__str__


FitOrStr: TypeAlias = Annotated[Fit | str, open_enum_validator(Fit)]
