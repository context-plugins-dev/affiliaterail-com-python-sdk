from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SizePreference(str, Enum):
    ANY = "any"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"

    __str__ = str.__str__


SizePreferenceOrStr: TypeAlias = Annotated[SizePreference | str, open_enum_validator(SizePreference)]
