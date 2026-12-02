from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .excluded import Excluded, ExcludedDict
from .source import Source, SourceDict


class Audience(SdkBaseModel):
    source: Source
    checked_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    included: int
    excluded: Excluded


class AudienceDict(TypedDict):
    source: SourceDict
    checked_at: RFC3339DateTime | None
    included: int
    excluded: ExcludedDict
