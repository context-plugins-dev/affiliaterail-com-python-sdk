from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind1AffiliaterailComRecruitAffiliatesAiApi(str, Enum):
    EMAIL = "email"
    SEARCH = "search"

    __str__ = str.__str__


Kind1AffiliaterailComRecruitAffiliatesAiApiOrStr: TypeAlias = Annotated[
    Kind1AffiliaterailComRecruitAffiliatesAiApi | str, open_enum_validator(Kind1AffiliaterailComRecruitAffiliatesAiApi)
]
