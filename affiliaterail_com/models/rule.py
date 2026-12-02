from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.action import ActionOrStr
from .enums.approval_mode import ApprovalModeOrStr
from .enums.rate_type import RateTypeOrStr
from .enums.status_affiliaterail_com_commission_rules_api import StatusAffiliaterailComCommissionRulesApiOrStr
from .enums.trigger import TriggerOrStr
from .rule_branch import RuleBranch, RuleBranchDict


class Rule(SdkBaseModel):
    id: str
    """Prefixed id (``flw_…``)"""

    object_: Literal["rule"] = Field(default="rule", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    group_id: str | None
    """Prefixed id (``grp_…``)"""

    partner_id: str | None
    """Prefixed id (``part_…``)"""

    name: str
    description: str | None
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
    switch_to_group_id: str | None
    """Prefixed id (``grp_…``)"""

    metadata: dict[str, Any] | None
    """Your own key/value data, stored as given"""

    branches: list[RuleBranch]
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class RuleDict(TypedDict):
    id: str
    object_: Literal["rule"]
    program_id: str
    group_id: str | None
    partner_id: str | None
    name: str
    description: str | None
    trigger: TriggerOrStr
    action: ActionOrStr
    rate_type: RateTypeOrStr
    rate_value: int
    approval_mode: ApprovalModeOrStr
    approval_delay_days: int | None
    priority: int
    status: StatusAffiliaterailComCommissionRulesApiOrStr
    switch_to_group_id: str | None
    metadata: dict[str, Any] | None
    branches: list[RuleBranchDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
