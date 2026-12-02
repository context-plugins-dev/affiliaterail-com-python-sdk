from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1PayoutsByIdMarkPaidErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1PayoutsByIdMarkPaidError:
    def map(self, status_code: int, content: bytes) -> PostV1PayoutsByIdMarkPaidErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_payouts_by_id_mark_paid_error_mapper: Final[
    ErrorMapper[PostV1PayoutsByIdMarkPaidErrorBody]
] = _PostV1PayoutsByIdMarkPaidError()
