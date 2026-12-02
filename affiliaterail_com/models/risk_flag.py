from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .customer_affiliaterail_com_risk_api import CustomerAffiliaterailComRiskApi, CustomerAffiliaterailComRiskApiDict
from .enums.severity import SeverityOrStr
from .enums.status1_affiliaterail_com_risk_api import Status1AffiliaterailComRiskApiOrStr
from .partner_affiliaterail_com_risk_api import PartnerAffiliaterailComRiskApi, PartnerAffiliaterailComRiskApiDict


class RiskFlag(SdkBaseModel):
    id: str
    """Prefixed id (``rsk_…``)"""

    object_: Literal["risk_flag"] = Field(default="risk_flag", alias="object")
    kind: str
    severity: SeverityOrStr
    status: Status1AffiliaterailComRiskApiOrStr
    evidence: dict[str, Any]
    """What the check saw: rates, ids, windows"""

    partner: PartnerAffiliaterailComRiskApi | None
    customer: CustomerAffiliaterailComRiskApi | None
    resolved_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    resolved_by: str | None
    resolution_note: str | None
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class RiskFlagDict(TypedDict):
    id: str
    object_: Literal["risk_flag"]
    kind: str
    severity: SeverityOrStr
    status: Status1AffiliaterailComRiskApiOrStr
    evidence: dict[str, Any]
    partner: PartnerAffiliaterailComRiskApiDict | None
    customer: CustomerAffiliaterailComRiskApiDict | None
    resolved_at: RFC3339DateTime | None
    resolved_by: str | None
    resolution_note: str | None
    created_at: RFC3339DateTime
