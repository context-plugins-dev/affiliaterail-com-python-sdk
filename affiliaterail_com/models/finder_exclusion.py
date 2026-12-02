from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind_affiliaterail_com_recruit_affiliates_ai_api import KindAffiliaterailComRecruitAffiliatesAiApiOrStr


class FinderExclusion(SdkBaseModel):
    id: str
    """Prefixed id (``fex_…``)"""

    object_: Literal["finder_exclusion"] = Field(default="finder_exclusion", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    kind: KindAffiliaterailComRecruitAffiliatesAiApiOrStr
    value: str
    source: str
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderExclusionDict(TypedDict):
    id: str
    object_: Literal["finder_exclusion"]
    brand_id: str
    kind: KindAffiliaterailComRecruitAffiliatesAiApiOrStr
    value: str
    source: str
    created_at: RFC3339DateTime
