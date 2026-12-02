from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComCustomersApi(str, Enum):
    LEAD = "lead"
    TRIAL = "trial"
    ACTIVE = "active"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusAffiliaterailComCustomersApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComCustomersApi | str, open_enum_validator(StatusAffiliaterailComCustomersApi)
]
