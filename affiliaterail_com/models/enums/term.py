from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Term(str, Enum):
    NET_15 = "net_15"
    NET_30 = "net_30"
    NET_60 = "net_60"

    __str__ = str.__str__


TermOrStr: TypeAlias = Annotated[Term | str, open_enum_validator(Term)]
