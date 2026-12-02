from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.deliverability import DeliverabilityOrStr
from .enums.verification import VerificationOrStr


class FinderRevealResult(SdkBaseModel):
    object_: Literal["finder_email_reveal"] = Field(default="finder_email_reveal", alias="object")
    prospect_id: str
    """Prefixed id (``fdi_…``)"""

    found: bool
    """True when a usable address came back, or the prospect already had one"""

    email: str | None
    verification: VerificationOrStr | None
    """``unverified`` covers catch-all domains too"""

    source: str | None
    """Deprecated. Always null. We no longer report where an address was found."""

    charged: bool
    """True when this call spent one email credit"""

    refunded: bool
    """True when the credit was spent and then given back because nothing usable came back"""

    already_revealed: bool
    reason_code: str | None
    """Why nothing was found: ``no_result``, ``invalid``, ``provider_failure``, ``timeout`` or ``budget``"""

    reason: str | None
    """The same, as a sentence you can show a person"""

    livemode: bool
    deliverability: DeliverabilityOrStr | None
    """What we know about whether the address takes mail: ``verified`` (the mail server accepted it), ``catch_all`` (the
    server accepts every address, so it may still bounce), ``mx_ok`` (not checked itself, but its domain has a mail
    server), ``unchecked`` (nothing checked, or the check timed out) or ``invalid``. Null when nothing was found."""


class FinderRevealResultDict(TypedDict):
    object_: Literal["finder_email_reveal"]
    prospect_id: str
    found: bool
    email: str | None
    verification: VerificationOrStr | None
    source: str | None
    charged: bool
    refunded: bool
    already_revealed: bool
    reason_code: str | None
    reason: str | None
    livemode: bool
    deliverability: DeliverabilityOrStr | None
