from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .branch import Branch, BranchDict
from .enums.action import ActionOrStr
from .enums.approval_mode import ApprovalModeOrStr
from .enums.rate_type import RateTypeOrStr
from .enums.status_affiliaterail_com_commission_rules_api import StatusAffiliaterailComCommissionRulesApiOrStr
from .enums.trigger import TriggerOrStr


class RuleSnapshot(SdkBaseModel):
    """The rule as it was BEFORE this edit"""

    id: str
    """Prefixed id (``flw_…``)"""

    name: str
    group_id: str | None
    """Prefixed id (``grp_…``)"""

    partner_id: str | None
    """Prefixed id (``part_…``)"""

    trigger: TriggerOrStr
    action: ActionOrStr
    rate_type: RateTypeOrStr
    rate_value: int
    """Basis points for percent, minor units for fixed. The fallback when no branch matches."""

    approval_mode: ApprovalModeOrStr
    approval_delay_days: int | None
    priority: int
    """Lower runs first"""

    status: StatusAffiliaterailComCommissionRulesApiOrStr
    branches: list[Branch]


class RuleSnapshotDict(TypedDict):
    id: str
    name: str
    group_id: str | None
    partner_id: str | None
    trigger: TriggerOrStr
    action: ActionOrStr
    rate_type: RateTypeOrStr
    rate_value: int
    approval_mode: ApprovalModeOrStr
    approval_delay_days: int | None
    priority: int
    status: StatusAffiliaterailComCommissionRulesApiOrStr
    branches: list[BranchDict]
