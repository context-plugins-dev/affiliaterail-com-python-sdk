from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_source import KindSourceOrStr


class Source(SdkBaseModel):
    kind: KindSourceOrStr
    list_id: str | None
    stage: str | None
    segment_id: str | None
    """The segment the campaign was picked from, when ``kind`` is ``segment``"""


class SourceDict(TypedDict):
    kind: KindSourceOrStr
    list_id: str | None
    stage: str | None
    segment_id: str | None
