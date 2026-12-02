from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class View(str, Enum):
    """Default ``discover``: matches scoring 60 and over, not saved-away, not hidden"""

    DISCOVER = "discover"
    POSSIBLE = "possible"
    SAVED = "saved"
    DEALS = "deals"
    HIDDEN = "hidden"
    EXISTING = "existing"
    CUSTOMERS = "customers"

    __str__ = str.__str__


ViewOrStr: TypeAlias = Annotated[View | str, open_enum_validator(View)]
