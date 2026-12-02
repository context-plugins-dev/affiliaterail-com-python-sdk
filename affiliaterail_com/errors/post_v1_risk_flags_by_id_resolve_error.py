from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1RiskFlagsByIdResolveErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1RiskFlagsByIdResolveError:
    def map(self, status_code: int, content: bytes) -> PostV1RiskFlagsByIdResolveErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_risk_flags_by_id_resolve_error_mapper: Final[
    ErrorMapper[PostV1RiskFlagsByIdResolveErrorBody]
] = _PostV1RiskFlagsByIdResolveError()
