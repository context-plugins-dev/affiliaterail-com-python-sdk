from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.rate_type import RateTypeOrStr
from .unions.condition_rule_branch_any_of import ConditionRuleBranchAnyOf, ConditionRuleBranchAnyOfDict


class RuleBranch(SdkBaseModel):
    id: str
    """Prefixed id (``flb_…``)"""

    object_: Literal["rule_branch"] = Field(default="rule_branch", alias="object")
    rule_id: str
    """Prefixed id (``flw_…``)"""

    position: int
    label: str | None
    conditions: ConditionRuleBranchAnyOf
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""

    rate_type: RateTypeOrStr
    rate_value: int
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class RuleBranchDict(TypedDict):
    id: str
    object_: Literal["rule_branch"]
    rule_id: str
    position: int
    label: str | None
    conditions: ConditionRuleBranchAnyOfDict
    rate_type: RateTypeOrStr
    rate_value: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
