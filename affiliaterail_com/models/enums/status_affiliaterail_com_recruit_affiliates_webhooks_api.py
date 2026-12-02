from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComRecruitAffiliatesWebhooksApi(str, Enum):
    PENDING = "pending"
    DELIVERED = "delivered"
    FAILED = "failed"

    __str__ = str.__str__


StatusAffiliaterailComRecruitAffiliatesWebhooksApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComRecruitAffiliatesWebhooksApi | str,
    open_enum_validator(StatusAffiliaterailComRecruitAffiliatesWebhooksApi),
]
