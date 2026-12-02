from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComPayoutBatchesApi(str, Enum):
    PENDING = "pending"
    NOT_ELIGIBLE = "not_eligible"

    __str__ = str.__str__


StatusAffiliaterailComPayoutBatchesApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComPayoutBatchesApi | str, open_enum_validator(StatusAffiliaterailComPayoutBatchesApi)
]
