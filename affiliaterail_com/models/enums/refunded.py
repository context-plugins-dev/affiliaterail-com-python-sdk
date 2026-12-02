from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Refunded(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


RefundedOrStr: TypeAlias = Annotated[Refunded | str, open_enum_validator(Refunded)]
