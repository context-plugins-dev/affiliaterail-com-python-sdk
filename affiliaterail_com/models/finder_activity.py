from __future__ import annotations

from typing import Any, Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .actor import Actor, ActorDict


class FinderActivity(SdkBaseModel):
    id: str
    """``fact_...``"""

    object_: Literal["finder_activity"] = Field(default="finder_activity", alias="object")
    verb: str
    """What happened, like ``stage.moved``, ``note.added`` or ``reply.received``. The list is in the API guide."""

    actor: Actor
    prospect_id: str | None
    prospect_name: str | None
    campaign_id: str | None
    deal_id: str | None
    data: dict[str, Any]
    """Small context: a stage pair, a reply kind, a count. Only the keys the API guide lists."""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderActivityDict(TypedDict):
    id: str
    object_: Literal["finder_activity"]
    verb: str
    actor: ActorDict
    prospect_id: str | None
    prospect_name: str | None
    campaign_id: str | None
    deal_id: str | None
    data: dict[str, Any]
    created_at: RFC3339DateTime
