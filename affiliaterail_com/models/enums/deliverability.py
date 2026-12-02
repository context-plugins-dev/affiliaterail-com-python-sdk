from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Deliverability(str, Enum):
    """What we know about whether the address takes mail: ``verified`` (the mail server accepted it), ``catch_all`` (the
    server accepts every address, so it may still bounce), ``mx_ok`` (not checked itself, but its domain has a mail
    server), ``unchecked`` (nothing checked, or the check timed out) or ``invalid``. Null when nothing was found."""

    VERIFIED = "verified"
    CATCH_ALL = "catch_all"
    MX_OK = "mx_ok"
    UNCHECKED = "unchecked"
    INVALID = "invalid"

    __str__ = str.__str__


DeliverabilityOrStr: TypeAlias = Annotated[Deliverability | str, open_enum_validator(Deliverability)]
