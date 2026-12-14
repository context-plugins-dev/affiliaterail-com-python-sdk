from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_actor import KindActorOrStr


class Actor(SdkBaseModel):
    kind: KindActorOrStr
    member_id: str | None
    """The teammate's id from ``GET /team``, or null for the system"""

    name: str | None


class ActorDict(TypedDict):
    kind: KindActorOrStr
    member_id: str | None
    name: str | None
