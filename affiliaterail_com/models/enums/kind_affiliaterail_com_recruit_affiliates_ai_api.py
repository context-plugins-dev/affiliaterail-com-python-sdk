from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindAffiliaterailComRecruitAffiliatesAiApi(str, Enum):
    EMAIL = "email"
    DOMAIN = "domain"
    YOUTUBE_CHANNEL = "youtube_channel"

    __str__ = str.__str__


KindAffiliaterailComRecruitAffiliatesAiApiOrStr: TypeAlias = Annotated[
    KindAffiliaterailComRecruitAffiliatesAiApi | str, open_enum_validator(KindAffiliaterailComRecruitAffiliatesAiApi)
]
