from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindSearch(str, Enum):
    EMAIL = "email"
    SEARCH = "search"

    __str__ = str.__str__


KindSearchOrStr: TypeAlias = Annotated[KindSearch | str, open_enum_validator(KindSearch)]
