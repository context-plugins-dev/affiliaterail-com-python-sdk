from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .counts import Counts, CountsDict
from .enums.status_sequence import StatusSequenceOrStr
from .enums.trigger_affiliaterail_com_messaging_api import TriggerAffiliaterailComMessagingApiOrStr


class SequenceModel(SdkBaseModel):
    id: str
    """Prefixed id (``seq_…``)"""

    object_: Literal["sequence"] = Field(default="sequence", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    status: StatusSequenceOrStr
    trigger: TriggerAffiliaterailComMessagingApiOrStr
    trigger_days: int | None
    steps: int
    counts: Counts
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class SequenceModelDict(TypedDict):
    id: str
    object_: Literal["sequence"]
    program_id: str
    name: str
    status: StatusSequenceOrStr
    trigger: TriggerAffiliaterailComMessagingApiOrStr
    trigger_days: int | None
    steps: int
    counts: CountsDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
