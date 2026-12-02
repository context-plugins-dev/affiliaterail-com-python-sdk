from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_affiliaterail_com_recruit_affiliates_ai_api import KindAffiliaterailComRecruitAffiliatesAiApiOrStr


class Entry(SdkBaseModel):
    kind: KindAffiliaterailComRecruitAffiliatesAiApiOrStr
    value: str


class EntryDict(TypedDict):
    kind: KindAffiliaterailComRecruitAffiliatesAiApiOrStr
    value: str
