from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

PostV1SequencesByIdResumeErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _PostV1SequencesByIdResumeError:
    def map(self, status_code: int, content: bytes) -> PostV1SequencesByIdResumeErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 422 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


post_v1_sequences_by_id_resume_error_mapper: Final[
    ErrorMapper[PostV1SequencesByIdResumeErrorBody]
] = _PostV1SequencesByIdResumeError()
