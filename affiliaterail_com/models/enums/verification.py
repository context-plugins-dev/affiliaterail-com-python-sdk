from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Verification(str, Enum):
    """``unverified`` covers catch-all domains too"""

    VERIFIED = "verified"
    UNVERIFIED = "unverified"

    __str__ = str.__str__


VerificationOrStr: TypeAlias = Annotated[Verification | str, open_enum_validator(Verification)]
