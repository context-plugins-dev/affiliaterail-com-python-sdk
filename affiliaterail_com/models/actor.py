from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind7 import Kind7OrStr


class Actor(SdkBaseModel):
    kind: Kind7OrStr
    member_id: str | None
    """The teammate's id from ``GET /team``, or null for the system"""

    name: str | None


class ActorDict(TypedDict):
    kind: Kind7OrStr
    member_id: str | None
    name: str | None
