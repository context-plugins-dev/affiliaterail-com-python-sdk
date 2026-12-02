from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComPartnersApi(str, Enum):
    """Suspend or reinstate. Approval of a pending partner goes through applications."""

    ACTIVE = "active"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusAffiliaterailComPartnersApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComPartnersApi | str, open_enum_validator(StatusAffiliaterailComPartnersApi)
]
