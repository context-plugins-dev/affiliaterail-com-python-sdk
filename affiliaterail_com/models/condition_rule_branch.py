from __future__ import annotations

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .unions.condition_rule_branch_any_of import ConditionRuleBranchAnyOf, ConditionRuleBranchAnyOfDict


class ConditionRuleBranch(SdkBaseModel):
    all: list[ConditionRuleBranchAnyOf]


class ConditionRuleBranchDict(TypedDict):
    all: list[ConditionRuleBranchAnyOfDict]
