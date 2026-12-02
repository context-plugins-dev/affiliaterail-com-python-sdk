from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.finder_error import FinderError

PostV1FinderWebhookDeliveriesByIdReplayErrorBody: TypeAlias = FinderError | RawError


@dataclass(frozen=True, slots=True)
class _PostV1FinderWebhookDeliveriesByIdReplayError:
    def map(self, status_code: int, content: bytes) -> PostV1FinderWebhookDeliveriesByIdReplayErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 404 | 409 | 422 | 429 | 501:
                return decode_json[FinderError](content)
            case _:
                return RawError(status_code, content)


post_v1_finder_webhook_deliveries_by_id_replay_error_mapper: Final[
    ErrorMapper[PostV1FinderWebhookDeliveriesByIdReplayErrorBody]
] = _PostV1FinderWebhookDeliveriesByIdReplayError()
