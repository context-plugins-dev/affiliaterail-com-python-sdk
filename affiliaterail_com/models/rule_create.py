from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .branch_without_position import BranchWithoutPosition, BranchWithoutPositionDict
from .enums.action import Action, ActionOrStr
from .enums.approval_mode import ApprovalMode, ApprovalModeOrStr
from .enums.rate_type import RateType, RateTypeOrStr
from .enums.status_affiliaterail_com_commission_rules_api import (
    StatusAffiliaterailComCommissionRulesApi,
    StatusAffiliaterailComCommissionRulesApiOrStr,
)
from .enums.trigger import Trigger, TriggerOrStr


class RuleCreate(SdkBaseModel):
    program_id: str
    """Prefixed id (``prg_…``)"""

    name: str
    description: OptionalNullable[str] = UNSET
    group_id: OptionalNullable[str] = UNSET
    """Prefixed id (``grp_…``)"""

    partner_id: OptionalNullable[str] = UNSET
    """Prefixed id (``part_…``)"""

    trigger: TriggerOrStr = Trigger.NEW_PAYMENT
    action: ActionOrStr = Action.GENERATE_COMMISSION
    rate_type: RateTypeOrStr = RateType.PERCENT
    rate_value: int = 2000
    approval_mode: ApprovalModeOrStr = ApprovalMode.IMMEDIATE
    approval_delay_days: OptionalNullable[int] = UNSET
    priority: int = 100
    status: StatusAffiliaterailComCommissionRulesApiOrStr = StatusAffiliaterailComCommissionRulesApi.ACTIVE
    branches: Optional[list[BranchWithoutPosition]] = UNSET


class RuleCreateDict(TypedDict):
    program_id: str
    name: str
    description: NotRequired[str | None]
    group_id: NotRequired[str | None]
    partner_id: NotRequired[str | None]
    trigger: NotRequired[TriggerOrStr]
    action: NotRequired[ActionOrStr]
    rate_type: NotRequired[RateTypeOrStr]
    rate_value: NotRequired[int]
    approval_mode: NotRequired[ApprovalModeOrStr]
    approval_delay_days: NotRequired[int | None]
    priority: NotRequired[int]
    status: NotRequired[StatusAffiliaterailComCommissionRulesApiOrStr]
    branches: NotRequired[list[BranchWithoutPositionDict]]
