from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComPayoutsApi(str, Enum):
    NOT_ELIGIBLE = "not_eligible"
    PENDING = "pending"
    PROCESSING = "processing"
    PAID = "paid"
    FAILED = "failed"

    __str__ = str.__str__


StatusAffiliaterailComPayoutsApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComPayoutsApi | str, open_enum_validator(StatusAffiliaterailComPayoutsApi)
]
