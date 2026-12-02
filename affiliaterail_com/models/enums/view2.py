from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class View2(str, Enum):
    """``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the latest and it's
    interested or a question. ``snoozed``, or ``all`` for everything sent."""

    REPLIES = "replies"
    NEEDS_REPLY = "needs_reply"
    SNOOZED = "snoozed"
    ALL = "all"

    __str__ = str.__str__


View2OrStr: TypeAlias = Annotated[View2 | str, open_enum_validator(View2)]
