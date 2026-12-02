from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.status_affiliaterail_com_risk_api import StatusAffiliaterailComRiskApi, StatusAffiliaterailComRiskApiOrStr


class RiskFlagResolve(SdkBaseModel):
    status: StatusAffiliaterailComRiskApiOrStr = StatusAffiliaterailComRiskApi.RESOLVED
    """``dismissed`` closes it as a false alarm"""

    note: str
    """What you found; required, and written to the audit log"""


class RiskFlagResolveDict(TypedDict):
    status: NotRequired[StatusAffiliaterailComRiskApiOrStr]
    note: str
