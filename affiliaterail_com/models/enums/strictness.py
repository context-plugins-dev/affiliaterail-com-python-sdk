from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strictness(str, Enum):
    """``boost`` ranks target countries higher; ``hide`` leaves known other countries out of Discover"""

    BOOST = "boost"
    HIDE = "hide"

    __str__ = str.__str__


StrictnessOrStr: TypeAlias = Annotated[Strictness | str, open_enum_validator(Strictness)]
