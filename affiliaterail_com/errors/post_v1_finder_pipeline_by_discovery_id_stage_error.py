from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.finder_error import FinderError

PostV1FinderPipelineByDiscoveryIdStageErrorBody: TypeAlias = FinderError | RawError


@dataclass(frozen=True, slots=True)
class _PostV1FinderPipelineByDiscoveryIdStageError:
    def map(self, status_code: int, content: bytes) -> PostV1FinderPipelineByDiscoveryIdStageErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 404 | 409 | 422 | 429 | 501:
                return decode_json[FinderError](content)
            case _:
                return RawError(status_code, content)


post_v1_finder_pipeline_by_discovery_id_stage_error_mapper: Final[
    ErrorMapper[PostV1FinderPipelineByDiscoveryIdStageErrorBody]
] = _PostV1FinderPipelineByDiscoveryIdStageError()
