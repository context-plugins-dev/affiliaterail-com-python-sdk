from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1WebhookEndpointsByIdRotateSecretErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1WebhookEndpointsByIdRotateSecretError:
    def map(self, status_code: int, content: bytes) -> PostV1WebhookEndpointsByIdRotateSecretErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_webhook_endpoints_by_id_rotate_secret_error_mapper: Final[
    ErrorMapper[PostV1WebhookEndpointsByIdRotateSecretErrorBody]
] = _PostV1WebhookEndpointsByIdRotateSecretError()
