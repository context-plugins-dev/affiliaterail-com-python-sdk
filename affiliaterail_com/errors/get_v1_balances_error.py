from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetV1BalancesErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetV1BalancesError:
    def map(self, status_code: int, content: bytes) -> GetV1BalancesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_v1_balances_error_mapper: Final[ErrorMapper[GetV1BalancesErrorBody]] = _GetV1BalancesError()
