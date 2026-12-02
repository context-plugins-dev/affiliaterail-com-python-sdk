from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1RulesByIdErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1RulesByIdError:
    def map(self, status_code: int, content: bytes) -> PostV1RulesByIdErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_rules_by_id_error_mapper: Final[ErrorMapper[PostV1RulesByIdErrorBody]] = _PostV1RulesByIdError()
