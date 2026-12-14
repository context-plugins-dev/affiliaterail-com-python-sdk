from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViewGetV1FinderThreads(str, Enum):
    """``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the latest and it's
    interested or a question. ``snoozed``, or ``all`` for everything sent."""

    REPLIES = "replies"
    NEEDS_REPLY = "needs_reply"
    SNOOZED = "snoozed"
    ALL = "all"

    __str__ = str.__str__


ViewGetV1FinderThreadsOrStr: TypeAlias = Annotated[
    ViewGetV1FinderThreads | str, open_enum_validator(ViewGetV1FinderThreads)
]
