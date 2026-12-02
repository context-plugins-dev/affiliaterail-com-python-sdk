from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.finder_error import FinderError

GetV1FinderCampaignsErrorBody: TypeAlias = FinderError | RawError


@dataclass(frozen=True, slots=True)
class _GetV1FinderCampaignsError:
    def map(self, status_code: int, content: bytes) -> GetV1FinderCampaignsErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 404 | 409 | 422 | 429 | 501:
                return decode_json[FinderError](content)
            case _:
                return RawError(status_code, content)


get_v1_finder_campaigns_error_mapper: Final[ErrorMapper[GetV1FinderCampaignsErrorBody]] = _GetV1FinderCampaignsError()
