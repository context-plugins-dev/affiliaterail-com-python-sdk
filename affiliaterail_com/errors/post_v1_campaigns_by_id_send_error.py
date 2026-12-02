from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1CampaignsByIdSendErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1CampaignsByIdSendError:
    def map(self, status_code: int, content: bytes) -> PostV1CampaignsByIdSendErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_campaigns_by_id_send_error_mapper: Final[
    ErrorMapper[PostV1CampaignsByIdSendErrorBody]
] = _PostV1CampaignsByIdSendError()
