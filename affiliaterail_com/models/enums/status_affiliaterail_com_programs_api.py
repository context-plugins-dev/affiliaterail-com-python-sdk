from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComProgramsApi(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"

    __str__ = str.__str__


StatusAffiliaterailComProgramsApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComProgramsApi | str, open_enum_validator(StatusAffiliaterailComProgramsApi)
]
