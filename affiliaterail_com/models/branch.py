from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.rate_type import RateTypeOrStr
from .unions.condition_rule_branch_any_of import ConditionRuleBranchAnyOf, ConditionRuleBranchAnyOfDict


class Branch(SdkBaseModel):
    id: str
    """Prefixed id (``flb_…``)"""

    position: int
    label: str | None
    conditions: ConditionRuleBranchAnyOf
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""

    rate_type: RateTypeOrStr
    rate_value: int


class BranchDict(TypedDict):
    id: str
    position: int
    label: str | None
    conditions: ConditionRuleBranchAnyOfDict
    rate_type: RateTypeOrStr
    rate_value: int
