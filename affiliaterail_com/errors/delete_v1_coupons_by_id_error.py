from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

DeleteV1CouponsByIdErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _DeleteV1CouponsByIdError:
    def map(self, status_code: int, content: bytes) -> DeleteV1CouponsByIdErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


delete_v1_coupons_by_id_error_mapper: Final[ErrorMapper[DeleteV1CouponsByIdErrorBody]] = _DeleteV1CouponsByIdError()
