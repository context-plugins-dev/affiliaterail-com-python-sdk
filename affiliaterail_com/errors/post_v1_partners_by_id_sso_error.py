from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1PartnersByIdSsoErrorBody: TypeAlias = Error | Any | RawError


@dataclass(frozen=True, slots=True)
class _PostV1PartnersByIdSsoError:
    def map(self, status_code: int, content: bytes) -> PostV1PartnersByIdSsoErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case 501:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


post_v1_partners_by_id_sso_error_mapper: Final[
    ErrorMapper[PostV1PartnersByIdSsoErrorBody]
] = _PostV1PartnersByIdSsoError()
