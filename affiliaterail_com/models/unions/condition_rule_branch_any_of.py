from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..condition import Condition, ConditionDict
from ..condition_rule_branch import ConditionRuleBranch, ConditionRuleBranchDict
from ..condition_rule_branch_with_any import ConditionRuleBranchWithAny, ConditionRuleBranchWithAnyDict
from ..condition_rule_branch_with_not import ConditionRuleBranchWithNot, ConditionRuleBranchWithNotDict

ConditionRuleBranchAnyOf: TypeAlias = Annotated[
    Condition | ConditionRuleBranch | ConditionRuleBranchWithAny | ConditionRuleBranchWithNot | Unknown,
    Field(union_mode="left_to_right"),
]
"""A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``. Numeric
ranges are inclusive."""

ConditionRuleBranchAnyOfDict: TypeAlias = (
    ConditionDict | ConditionRuleBranchDict | ConditionRuleBranchWithAnyDict | ConditionRuleBranchWithNotDict
)
