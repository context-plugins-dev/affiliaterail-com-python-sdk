from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Understood(SdkBaseModel):
    """The filters the question set. Only what the question said or plainly meant"""

    topic: Optional[str] = UNSET
    country: Optional[str] = UNSET
    language: Optional[str] = UNSET
    types: Optional[list[str]] = UNSET
    network: Optional[str] = UNSET
    open_to_brand_work: Optional[bool] = UNSET
    promotes_rival: Optional[bool] = UNSET
    mentions_brand: Optional[bool] = UNSET
    posted_within_days: Optional[int] = UNSET
    audience_min: Optional[int] = UNSET
    audience_max: Optional[int] = UNSET
    has_email: Optional[bool] = UNSET
    coupon_sites: Optional[bool] = UNSET


class UnderstoodDict(TypedDict):
    topic: NotRequired[str]
    country: NotRequired[str]
    language: NotRequired[str]
    types: NotRequired[list[str]]
    network: NotRequired[str]
    open_to_brand_work: NotRequired[bool]
    promotes_rival: NotRequired[bool]
    mentions_brand: NotRequired[bool]
    posted_within_days: NotRequired[int]
    audience_min: NotRequired[int]
    audience_max: NotRequired[int]
    has_email: NotRequired[bool]
    coupon_sites: NotRequired[bool]
