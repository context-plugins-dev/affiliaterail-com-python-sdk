from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindSource(str, Enum):
    LIST = "list"
    STAGE = "stage"
    SEGMENT = "segment"

    __str__ = str.__str__


KindSourceOrStr: TypeAlias = Annotated[KindSource | str, open_enum_validator(KindSource)]
