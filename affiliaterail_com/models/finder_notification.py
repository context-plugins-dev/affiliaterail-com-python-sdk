from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class FinderNotification(SdkBaseModel):
    id: str
    """Prefixed id (``fnt_…``)"""

    object_: Literal["finder_notification"] = Field(default="finder_notification", alias="object")
    kind: str
    title: str
    detail: str
    href: str
    """A path in the app"""

    read_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""


class FinderNotificationDict(TypedDict):
    id: str
    object_: Literal["finder_notification"]
    kind: str
    title: str
    detail: str
    href: str
    read_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
