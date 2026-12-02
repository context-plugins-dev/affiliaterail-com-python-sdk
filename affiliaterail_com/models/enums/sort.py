from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort(str, Enum):
    """Default ``fit``: best score first"""

    FIT = "fit"
    AUDIENCE = "audience"
    RELEVANCE = "relevance"
    PUBLISHED = "published"
    DISCOVERED = "discovered"

    __str__ = str.__str__


SortOrStr: TypeAlias = Annotated[Sort | str, open_enum_validator(Sort)]
