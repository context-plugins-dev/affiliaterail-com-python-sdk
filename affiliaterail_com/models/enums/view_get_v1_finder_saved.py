from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewGetV1FinderSaved(str, Enum):
    """Default ``saved``"""

    SAVED = "saved"
    DEALS = "deals"
    HIDDEN = "hidden"

    __str__ = str.__str__


ViewGetV1FinderSavedOrStr: TypeAlias = Annotated[ViewGetV1FinderSaved | str, open_enum_validator(ViewGetV1FinderSaved)]
