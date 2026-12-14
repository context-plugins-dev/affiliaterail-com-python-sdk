from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeErrorModel(str, Enum):
    AUTHENTICATION_ERROR = "authentication_error"
    PERMISSION_ERROR = "permission_error"
    INVALID_REQUEST_ERROR = "invalid_request_error"
    NOT_FOUND_ERROR = "not_found_error"
    CONFLICT_ERROR = "conflict_error"
    RATE_LIMIT_ERROR = "rate_limit_error"
    PLAN_ERROR = "plan_error"
    NOT_IMPLEMENTED_ERROR = "not_implemented_error"
    API_ERROR = "api_error"

    __str__ = str.__str__


TypeErrorModelOrStr: TypeAlias = Annotated[TypeErrorModel | str, open_enum_validator(TypeErrorModel)]
