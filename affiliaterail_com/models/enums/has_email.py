from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HasEmail(str, Enum):
    TRUE = "true"
    FALSE = "false"

    __str__ = str.__str__


HasEmailOrStr: TypeAlias = Annotated[HasEmail | str, open_enum_validator(HasEmail)]
