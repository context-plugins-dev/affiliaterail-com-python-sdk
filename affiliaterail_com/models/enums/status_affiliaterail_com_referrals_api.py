from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComReferralsApi(str, Enum):
    VISIT = "visit"
    LEAD = "lead"
    CONVERTED = "converted"

    __str__ = str.__str__


StatusAffiliaterailComReferralsApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComReferralsApi | str, open_enum_validator(StatusAffiliaterailComReferralsApi)
]
