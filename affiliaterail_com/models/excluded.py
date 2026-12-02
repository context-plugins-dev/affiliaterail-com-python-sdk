from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Excluded(SdkBaseModel):
    existing_affiliate: Optional[int] = UNSET
    do_not_contact: Optional[int] = UNSET
    rule_excluded: Optional[int] = UNSET
    same_person: Optional[int] = UNSET
    no_email: Optional[int] = UNSET
    invalid_email: Optional[int] = UNSET
    unverified_email: Optional[int] = UNSET
    suppressed: Optional[int] = UNSET
    already_contacted: Optional[int] = UNSET
    not_open: Optional[int] = UNSET
    over_limit: Optional[int] = UNSET


class ExcludedDict(TypedDict):
    existing_affiliate: NotRequired[int]
    do_not_contact: NotRequired[int]
    rule_excluded: NotRequired[int]
    same_person: NotRequired[int]
    no_email: NotRequired[int]
    invalid_email: NotRequired[int]
    unverified_email: NotRequired[int]
    suppressed: NotRequired[int]
    already_contacted: NotRequired[int]
    not_open: NotRequired[int]
    over_limit: NotRequired[int]
