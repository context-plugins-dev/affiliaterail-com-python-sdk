from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComRecruitAffiliatesAiApi(str, Enum):
    """``saved`` terms can change. ``agreed`` and ``activated`` are frozen."""

    SAVED = "saved"
    AGREED = "agreed"
    ACTIVATED = "activated"

    __str__ = str.__str__


StatusAffiliaterailComRecruitAffiliatesAiApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComRecruitAffiliatesAiApi | str,
    open_enum_validator(StatusAffiliaterailComRecruitAffiliatesAiApi),
]
