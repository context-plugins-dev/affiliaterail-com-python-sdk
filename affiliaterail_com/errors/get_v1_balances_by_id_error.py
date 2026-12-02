from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetV1BalancesByIdErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetV1BalancesByIdError:
    def map(self, status_code: int, content: bytes) -> GetV1BalancesByIdErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_v1_balances_by_id_error_mapper: Final[ErrorMapper[GetV1BalancesByIdErrorBody]] = _GetV1BalancesByIdError()
