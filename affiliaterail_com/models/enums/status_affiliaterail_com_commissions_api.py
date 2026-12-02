from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComCommissionsApi(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    DUE = "due"
    PAID = "paid"
    REJECTED = "rejected"
    VOIDED = "voided"

    __str__ = str.__str__


StatusAffiliaterailComCommissionsApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComCommissionsApi | str, open_enum_validator(StatusAffiliaterailComCommissionsApi)
]
