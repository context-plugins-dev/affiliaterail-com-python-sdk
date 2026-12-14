from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.v1_partners409_error_post_v1_partners import V1Partners409ErrorPostV1Partners

PostV1PartnersErrorBody: TypeAlias = Error | V1Partners409ErrorPostV1Partners | RawError


@dataclass(frozen=True, slots=True)
class _PostV1PartnersError:
    def map(self, status_code: int, content: bytes) -> PostV1PartnersErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case 409:
                return decode_json[V1Partners409ErrorPostV1Partners](content)
            case _:
                return RawError(status_code, content)


post_v1_partners_error_mapper: Final[ErrorMapper[PostV1PartnersErrorBody]] = _PostV1PartnersError()
