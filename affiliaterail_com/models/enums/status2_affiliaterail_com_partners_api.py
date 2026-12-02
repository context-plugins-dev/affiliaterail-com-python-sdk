from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status2AffiliaterailComPartnersApi(str, Enum):
    """``pending`` puts the partner in the review queue instead of activating them"""

    ACTIVE = "active"
    PENDING = "pending"

    __str__ = str.__str__


Status2AffiliaterailComPartnersApiOrStr: TypeAlias = Annotated[
    Status2AffiliaterailComPartnersApi | str, open_enum_validator(Status2AffiliaterailComPartnersApi)
]
