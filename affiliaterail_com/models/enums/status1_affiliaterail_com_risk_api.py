from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1AffiliaterailComRiskApi(str, Enum):
    OPEN = "open"
    REVIEWING = "reviewing"
    RESOLVED = "resolved"
    DISMISSED = "dismissed"

    __str__ = str.__str__


Status1AffiliaterailComRiskApiOrStr: TypeAlias = Annotated[
    Status1AffiliaterailComRiskApi | str, open_enum_validator(Status1AffiliaterailComRiskApi)
]
