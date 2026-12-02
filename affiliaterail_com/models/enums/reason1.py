from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason1(str, Enum):
    ASKED_NOT_TO = "asked_not_to"
    BAD_EXPERIENCE = "bad_experience"
    PARTNER_CONFLICT = "partner_conflict"
    LEGAL = "legal"
    OTHER = "other"

    __str__ = str.__str__


Reason1OrStr: TypeAlias = Annotated[Reason1 | str, open_enum_validator(Reason1)]
