from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComRiskApi(str, Enum):
    """``dismissed`` closes it as a false alarm"""

    RESOLVED = "resolved"
    DISMISSED = "dismissed"

    __str__ = str.__str__


StatusAffiliaterailComRiskApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComRiskApi | str, open_enum_validator(StatusAffiliaterailComRiskApi)
]
