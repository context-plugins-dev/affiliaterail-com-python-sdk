from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind3 import Kind3OrStr


class Source(SdkBaseModel):
    kind: Kind3OrStr
    list_id: str | None
    stage: str | None
    segment_id: str | None
    """The segment the campaign was picked from, when ``kind`` is ``segment``"""


class SourceDict(TypedDict):
    kind: Kind3OrStr
    list_id: str | None
    stage: str | None
    segment_id: str | None
