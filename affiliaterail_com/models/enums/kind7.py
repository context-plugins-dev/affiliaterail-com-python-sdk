from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind7(str, Enum):
    MEMBER = "member"
    SYSTEM = "system"

    __str__ = str.__str__


Kind7OrStr: TypeAlias = Annotated[Kind7 | str, open_enum_validator(Kind7)]
