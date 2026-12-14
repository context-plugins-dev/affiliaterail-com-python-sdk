from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.rate_type import RateTypeOrStr
from .unions.condition_rule_branch_any_of import ConditionRuleBranchAnyOf, ConditionRuleBranchAnyOfDict


class BranchWithoutPosition(SdkBaseModel):
    id: Optional[str] = UNSET
    """Prefixed id (``flb_…``)"""

    label: OptionalNullable[str] = UNSET
    conditions: ConditionRuleBranchAnyOf
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""

    rate_type: RateTypeOrStr
    rate_value: int


class BranchWithoutPositionDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str | None]
    conditions: ConditionRuleBranchAnyOfDict
    rate_type: RateTypeOrStr
    rate_value: int
