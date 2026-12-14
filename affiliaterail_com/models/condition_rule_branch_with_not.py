from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel

if TYPE_CHECKING:
    from .unions.condition_rule_branch_any_of import ConditionRuleBranchAnyOf, ConditionRuleBranchAnyOfDict


class ConditionRuleBranchWithNot(SdkBaseModel):
    not_: ConditionRuleBranchAnyOf = Field(alias="not")
    """A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``.
    Numeric ranges are inclusive."""


class ConditionRuleBranchWithNotDict(TypedDict):
    not_: ConditionRuleBranchAnyOfDict
