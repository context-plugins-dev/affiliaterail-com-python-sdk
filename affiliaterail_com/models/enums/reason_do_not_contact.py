from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonDoNotContact(str, Enum):
    ASKED_NOT_TO = "asked_not_to"
    BAD_EXPERIENCE = "bad_experience"
    PARTNER_CONFLICT = "partner_conflict"
    LEGAL = "legal"
    OTHER = "other"

    __str__ = str.__str__


ReasonDoNotContactOrStr: TypeAlias = Annotated[ReasonDoNotContact | str, open_enum_validator(ReasonDoNotContact)]
