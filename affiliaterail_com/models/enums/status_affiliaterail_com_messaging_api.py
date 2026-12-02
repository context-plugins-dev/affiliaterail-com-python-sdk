from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComMessagingApi(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    SENDING = "sending"
    PAUSED = "paused"
    SENT = "sent"

    __str__ = str.__str__


StatusAffiliaterailComMessagingApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComMessagingApi | str, open_enum_validator(StatusAffiliaterailComMessagingApi)
]
