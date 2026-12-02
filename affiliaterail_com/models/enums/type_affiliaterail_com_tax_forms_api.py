from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAffiliaterailComTaxFormsApi(str, Enum):
    W9 = "w9"
    W8BEN = "w8ben"
    W8BENE = "w8bene"

    __str__ = str.__str__


TypeAffiliaterailComTaxFormsApiOrStr: TypeAlias = Annotated[
    TypeAffiliaterailComTaxFormsApi | str, open_enum_validator(TypeAffiliaterailComTaxFormsApi)
]
