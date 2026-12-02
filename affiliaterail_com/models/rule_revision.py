from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .rule_snapshot import RuleSnapshot, RuleSnapshotDict


class RuleRevision(SdkBaseModel):
    id: str
    """Prefixed id (``flr_…``)"""

    object_: Literal["rule_revision"] = Field(default="rule_revision", alias="object")
    rule_id: str
    """Prefixed id (``flw_…``)"""

    program_id: str
    """Prefixed id (``prg_…``)"""

    snapshot: RuleSnapshot
    """The rule as it was BEFORE this edit"""

    changed_by: str | None
    """The signed-in merchant who saved the edit, or null when it came from the API, an import or a job"""

    created_at: RFC3339DateTime
    """When this version stopped being true, which is when the edit that replaced it was saved"""


class RuleRevisionDict(TypedDict):
    id: str
    object_: Literal["rule_revision"]
    rule_id: str
    program_id: str
    snapshot: RuleSnapshotDict
    changed_by: str | None
    created_at: RFC3339DateTime
