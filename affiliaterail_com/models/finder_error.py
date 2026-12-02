from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_affiliaterail_com_recruit_affiliates_webhooks_api import (
    ErrorAffiliaterailComRecruitAffiliatesWebhooksApi,
    ErrorAffiliaterailComRecruitAffiliatesWebhooksApiDict,
)


class FinderError(SdkBaseModel):
    error: ErrorAffiliaterailComRecruitAffiliatesWebhooksApi


class FinderErrorDict(TypedDict):
    error: ErrorAffiliaterailComRecruitAffiliatesWebhooksApiDict
