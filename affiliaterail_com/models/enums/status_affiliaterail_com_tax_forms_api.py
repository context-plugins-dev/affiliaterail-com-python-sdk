from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAffiliaterailComTaxFormsApi(str, Enum):
    NOT_REQUIRED = "not_required"
    REQUIRED = "required"
    SUBMITTED = "submitted"
    EXPIRED = "expired"
    SUPERSEDED = "superseded"

    __str__ = str.__str__


StatusAffiliaterailComTaxFormsApiOrStr: TypeAlias = Annotated[
    StatusAffiliaterailComTaxFormsApi | str, open_enum_validator(StatusAffiliaterailComTaxFormsApi)
]
