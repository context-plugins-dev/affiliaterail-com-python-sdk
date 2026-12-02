from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetV1WebhookEndpointsByIdDeliveriesErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetV1WebhookEndpointsByIdDeliveriesError:
    def map(self, status_code: int, content: bytes) -> GetV1WebhookEndpointsByIdDeliveriesErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_v1_webhook_endpoints_by_id_deliveries_error_mapper: Final[
    ErrorMapper[GetV1WebhookEndpointsByIdDeliveriesErrorBody]
] = _GetV1WebhookEndpointsByIdDeliveriesError()
