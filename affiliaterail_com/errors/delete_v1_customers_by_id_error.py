from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DeleteV1CustomersByIdErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DeleteV1CustomersByIdError:
    def map(self, status_code: int, content: bytes) -> DeleteV1CustomersByIdErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


delete_v1_customers_by_id_error_mapper: Final[
    ErrorMapper[DeleteV1CustomersByIdErrorBody]
] = _DeleteV1CustomersByIdError()
