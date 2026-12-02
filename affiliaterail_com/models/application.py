from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class Application(SdkBaseModel):
    id: str
    """Prefixed id (``app_…``)"""

    object_: Literal["application"] = Field(default="application", alias="object")
    program_id: str
    """Prefixed id (``prg_…``)"""

    group_id: str | None
    """Prefixed id (``grp_…``)"""

    partner_id: str | None
    """Prefixed id (``part_…``)"""

    email: str
    answers: Optional[Any] = UNSET
    source: str | None
    status: StatusOrStr
    reviewed_by_user_id: str | None
    reviewed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    rejection_reason: str | None
    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""


class ApplicationDict(TypedDict):
    id: str
    object_: Literal["application"]
    program_id: str
    group_id: str | None
    partner_id: str | None
    email: str
    answers: NotRequired[Any]
    source: str | None
    status: StatusOrStr
    reviewed_by_user_id: str | None
    reviewed_at: RFC3339DateTime | None
    rejection_reason: str | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
