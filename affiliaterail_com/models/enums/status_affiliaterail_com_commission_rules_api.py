from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComCommissionRulesApi(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

    __str__ = str.__str__


StatusAffiliaterailComCommissionRulesApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComCommissionRulesApi | str, open_enum_validator(StatusAffiliaterailComCommissionRulesApi)
]
