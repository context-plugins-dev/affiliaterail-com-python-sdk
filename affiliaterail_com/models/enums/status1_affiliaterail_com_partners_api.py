from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1AffiliaterailComPartnersApi(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    DECLINED = "declined"
    SUSPENDED = "suspended"

    __str__ = str.__str__


Status1AffiliaterailComPartnersApiOrStr: TypeAlias = Annotated[
    Status1AffiliaterailComPartnersApi | str, open_enum_validator(Status1AffiliaterailComPartnersApi)
]
