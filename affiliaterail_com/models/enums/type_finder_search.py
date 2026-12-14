from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFinderSearch(str, Enum):
    TOPIC = "topic"
    COMPETITOR = "competitor"
    LOOKALIKE = "lookalike"
    CLONE = "clone"

    __str__ = str.__str__


TypeFinderSearchOrStr: TypeAlias = Annotated[TypeFinderSearch | str, open_enum_validator(TypeFinderSearch)]
