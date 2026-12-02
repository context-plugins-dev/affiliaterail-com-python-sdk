from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerAffiliaterailComMessagingApi(str, Enum):
    APPROVED = "approved"
    IDLE = "idle"
    FIRST_COMMISSION = "first_commission"

    __str__ = str.__str__


TriggerAffiliaterailComMessagingApiOrStr: TypeAlias = Annotated[
    TriggerAffiliaterailComMessagingApi | str, open_enum_validator(TriggerAffiliaterailComMessagingApi)
]
