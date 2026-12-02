from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class View1(str, Enum):
    """Default ``saved``"""

    SAVED = "saved"
    DEALS = "deals"
    HIDDEN = "hidden"

    __str__ = str.__str__


View1OrStr: TypeAlias = Annotated[View1 | str, open_enum_validator(View1)]
